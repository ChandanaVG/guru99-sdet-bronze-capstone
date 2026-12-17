# Guru99 Bank - SDET Bronze Capstone

Python + Selenium + Pytest automation framework using Page Object Model (POM), OpenPyXL test data, and `.env` configuration.

## Project structure

```text
guru99_sdet_capstone/
├── pages/
│   ├── login_page.py
│   └── manager_home_page.py
├── tests/
│   └── test_guru99_bank.py
├── utils/
│   ├── config.py
│   └── excel_reader.py
├── test_data/
│   └── TestData.xlsx
├── outputs/
│   └── screenshots/
├── .env
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## 1. Set up the project (Windows)

Open this folder in VS Code or PyCharm. In the terminal:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Selenium 4 uses Selenium Manager to locate/download the compatible browser driver in most standard setups. Install Chrome and/or Microsoft Edge on your machine.

## 2. Configure `.env`

The `.env` file contains the application URL, browser name, and expected page titles. Set:

```env
BROWSER=chrome
```

or use `BROWSER=edge`. The browser value is case-insensitive. Do not commit `.env` if it contains private or environment-specific values; `.env.example` is safe to commit.

## 3. Add your one valid login credential to Excel

Open `test_data/TestData.xlsx`. It has two rows:

| Field | Value |
|---|---|
| User ID | enter your generated Guru99 user ID |
| Password | enter your generated Guru99 password |

Generate the credentials manually on the Guru99 page as described in your assignment, then fill the two Value cells. Keep only one credential pair in the workbook. Do not put credentials in Python files.

## 4. Run the tests

Run all five test cases:

```bash
pytest
```

Run a specific test:

```bash
pytest tests/test_guru99_bank.py::test_tc3_successful_login
```

Run using Edge by changing `BROWSER=edge` in `.env`, then execute `pytest` again.

## 5. Screenshots

The `driver` fixture in `conftest.py` automatically saves a screenshot after each test to:

```text
outputs/screenshots/
```

Screenshots are named using the test name and timestamp. The `outputs` folder is already included in the repository. Screenshots are captured at the end of each test, including failed tests, as long as the browser session remains available.

## 6. Test case mapping

- TC-1: Login page title
- TC-2: User ID, Password, LOGIN and RESET presence
- TC-3: Successful login using Excel credentials; verifies manager screen and URL traversal
- TC-4: Manager home page title
- TC-5: Manager and New Customer links

## 7. Push to GitHub

Create an empty repository on GitHub, then run these commands from the project folder:

```bash
git init
git add .
git commit -m "Add Guru99 Bank Selenium Pytest POM framework"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your repository URL.

Before pushing, check that `.env` is not staged:

```bash
git status
```

If `.env` was already staged, unstage it with `git rm --cached .env`. The `.gitignore` excludes it. You can commit `.env.example`, source code, Excel template, and generated screenshots.

## Notes

- The framework does not hardcode the application URL, browser choice, or page titles; those values are read from `.env`.
- Element locators are defined in the relevant Page Object classes.
- The Excel reader is a static method and is shared by the login tests.
- If Guru99 changes its page markup or the demo service is unavailable, selectors or expected behavior may need updating.
