from core.driver import start_driver
from core.popup_handler import close_all_popups
from modules.push_engine import push_products
import time

def main():
    driver = start_driver()
    driver.get("https://seller.shopee.co.id/portal/product/list/all")
    time.sleep(5)

    close_all_popups(driver)
    push_products(driver)

    print("✅ Semua task selesai")
    input("Tekan ENTER untuk keluar...")
    driver.quit()

if __name__ == "__main__":
    main()
