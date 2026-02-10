from selenium.webdriver.common.by import By
import time

POPUP_BUTTON_TEXTS = [
    "Tutup", "OK", "Mengerti", "Saya Mengerti", "Nanti"
]

def close_all_popups(driver):
    time.sleep(2)
    buttons = driver.find_elements(By.XPATH, "//button")
    for btn in buttons:
        try:
            text = btn.text.strip()
            if text in POPUP_BUTTON_TEXTS:
                btn.click()
                time.sleep(0.5)
        except:
            pass
