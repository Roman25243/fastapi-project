import gspread
from oauth2client.service_account import ServiceAccountCredentials
from storage import ScriptStorage


class GoogleSheetsStorage(ScriptStorage):

    def __init__(self, creds_file="credentials.json", sheet_name="Scripts"):
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/drive"
        ]

        creds = ServiceAccountCredentials.from_json_keyfile_name(creds_file, scope)
        client = gspread.authorize(creds)

        sheet = client.open(sheet_name).sheet1
        records = sheet.get_all_records()

        self.scripts = {row["name"]: row["text"] for row in records}

    def get_all(self):
        return list(self.scripts.keys())

    def get_by_name(self, name: str):
        return self.scripts.get(name)