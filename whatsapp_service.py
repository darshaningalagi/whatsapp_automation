import time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


WHATSAPP_URL = "https://web.whatsapp.com"


def start_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("user-data-dir=./chrome_profile")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get(WHATSAPP_URL)

    print("If first time, scan QR. After that it won't ask again.")
    time.sleep(15)

    return driver


def send_message(driver, phone, message):
    encoded_message = urllib.parse.quote(message)

    url = f"{WHATSAPP_URL}/send?phone={phone}&text={encoded_message}"

    driver.get(url)
    time.sleep(8)

    try:
        send_button = driver.find_element(By.XPATH, "//button[@aria-label='Send']")
        send_button.click()
        time.sleep(3)
        return True
    except Exception as e:
        print("Send failed:", e)
        return False