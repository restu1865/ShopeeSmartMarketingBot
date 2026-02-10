import time, random
from selenium.webdriver.common.by import By
from utils.logger import log

PUSH_XPATHS = [
    ".//button[.//span[contains(text(),'Naikkan')]]",
    ".//button[contains(text(),'Naikkan')]",
    ".//button[.//span[contains(text(),'Push')]]"
]

def find_push_button(product):
    for xp in PUSH_XPATHS:
        try:
            return product.find_element(By.XPATH, xp)
        except:
            continue
    return None

def push_products(driver):
    products = driver.find_elements(By.XPATH, "//div[@role='row']")
    log(f"Produk terdeteksi: {len(products)}")

    for i, product in enumerate(products, 1):
        try:
            driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", product
            )
            time.sleep(random.uniform(1, 2))

            btn = find_push_button(product)
            if not btn:
                log(f"Produk {i} tidak punya tombol push")
                continue

            if btn.get_attribute("disabled"):
                log(f"Produk {i} cooldown")
                continue

            driver.execute_script("arguments[0].click();", btn)
            log(f"🔥 Produk {i} berhasil di-push")
            time.sleep(random.uniform(5, 8))

        except Exception as e:
            log(f"Produk {i} gagal ({str(e)[:40]})")
