import os
from datetime import datetime

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

load_dotenv()


@pytest.fixture
def driver(request):
    browser_name = os.getenv("BROWSER", "chrome").strip().lower()

    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        browser = webdriver.Chrome(options=options)  # Selenium Manager handles the driver
    elif browser_name == "edge":
        options = EdgeOptions()
        options.add_argument("--start-maximized")
        browser = webdriver.Edge(options=options)
    else:
        raise ValueError("Unsupported BROWSER value. Use 'chrome' or 'edge' in .env")

    browser.implicitly_wait(5)
    yield browser

    # Keep a screenshot of the final state of every test in outputs/screenshots.
    output_dir = os.path.join("outputs", "screenshots")
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    test_name = request.node.name
    safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in test_name)
    browser.save_screenshot(os.path.join(output_dir, f"{safe_name}_{timestamp}.png"))
    browser.quit()
