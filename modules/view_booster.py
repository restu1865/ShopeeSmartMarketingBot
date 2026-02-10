import time, random
from selenium.webdriver.common.by import By
from utils.logger import log

def boost_views(driver, limit=5):
    products = driver.find_elements(By.XPATH, "//div[@role='row']")
    log(f"View booster aktif ({min(limit, len(products))} produk)")

    for i, product in enumerate(products[:limit], 1):
        try:
            driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", product
            )
            time.sleep(random.uniform(1.5, 2.5))

            product.click()
            log(f"Open produk #{i}")
            time.sleep(random.uniform(4, 7))

            driver.back()
            time.sleep(random.uniform(2, 4))
        except:
            log(f"View booster gagal di produk #{i}")
