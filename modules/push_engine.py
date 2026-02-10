import time, random
from selenium.webdriver.common.by import By
from utils.logger import log

def push_products(driver):
    products = driver.find_elements(By.XPATH, "//div[@role='row']")
    log(f"Produk terdeteksi: {len(products)}")

    for i, product in enumerate(products, 1):
        try:
            btn = product.find_element(
                By.XPATH,
                ".//button[.//span[contains(text(),'Naikkan')]]"
            )
            if "disabled" in btn.get_attribute("class"):
                log(f"Produk {i} cooldown")
                continue

            driver.execute_script("arguments[0].click();", btn)
            log(f"Produk {i} di-push")
            time.sleep(random.uniform(4,7))
        except:
            log(f"Produk {i} gagal")
