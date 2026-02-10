from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def start_driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--user-data-dir=shopee_session")

    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
