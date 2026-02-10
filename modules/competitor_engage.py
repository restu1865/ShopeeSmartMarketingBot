import time, random
from selenium.webdriver.common.by import By
from utils.logger import log

def engage_competitor(driver, shop_url):
    driver.get(shop_url)
    time.sleep(5)

    try:
        follow = driver.find_element(By.XPATH, "//button[.//span[text()='Ikuti']]")
        follow.click()
        log("Follow toko kompetitor")
        time.sleep(2)
    except:
        log("Sudah follow / tidak tersedia")

    products = driver.find_elements(By.XPATH, "//div[contains(@class,'product')]")
    for product in products[:2]:
        try:
            product.click()
            time.sleep(random.uniform(3,5))

            like = driver.find_element(By.XPATH, "//button[contains(@class,'like')]")
            like.click()
            log("Like produk kompetitor")

            driver.back()
            time.sleep(random.uniform(2,4))
        except:
            pass
