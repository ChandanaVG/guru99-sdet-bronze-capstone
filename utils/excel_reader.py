from pathlib import Path
from openpyxl import load_workbook


class ExcelReader:
    @staticmethod
    def get_login_credentials(file_path=None):
        """Read the single login credential stored as Field/Value rows in TestData.xlsx."""
        if file_path is None:
            file_path = Path(__file__).resolve().parents[1] / "test_data" / "TestData.xlsx"

        workbook = load_workbook(file_path, data_only=True)
        sheet = workbook.active
        credentials = {}

        for field, value in sheet.iter_rows(min_row=2, max_col=2, values_only=True):
            if field and value:
                credentials[str(field).strip()] = str(value).strip()

        workbook.close()

        user_id = credentials.get("User ID")
        password = credentials.get("Password")
        if not user_id or not password:
            raise ValueError(
                "TestData.xlsx must contain one valid credential. Fill the Value cells "
                "for 'User ID' and 'Password' before running the login tests."
            )
        return user_id, password
