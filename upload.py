import os
import ssl

# 学習・課題用：SSL証明書エラー回避
os.environ["PYTHONHTTPSVERIFY"] = "0"
ssl._create_default_https_context = ssl._create_unverified_context

import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/drive.file"]

def main():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )
            flow.oauth2session.verify = False
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build("drive", "v3", credentials=creds)

    file_path = "sample.txt"

    file_metadata = {
        "name": "sample.txt"
    }

    media = MediaFileUpload(
        file_path,
        mimetype="text/plain"
    )

    uploaded_file = service.files().create(
        body=file_metadata,
        media_body=media,
        fields="id, name"
    ).execute()

    print("アップロード完了！")
    print(f"ファイル名: {uploaded_file.get('name')}")
    print(f"ファイルID: {uploaded_file.get('id')}")

if __name__ == "__main__":
    print("処理開始")
    main()
    print("処理終了")