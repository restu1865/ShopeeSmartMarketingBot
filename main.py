import time

from core.driver import start_driver
from core.popup_handler import close_all_popups
from core.scheduler import wait_for_golden_hour
from core.daily_scheduler import wait_daily

from modules.push_engine import push_products
from modules.view_booster import boost_views
from modules.chat_auto import auto_chat
from modules.competitor_engage import engage_competitor

from utils.logger import log


PRODUCT_URL = "https://seller.shopee.co.id/portal/product/list/all"
COMPETITOR_URL = "https://shopee.co.id/nama_toko_kompetitor"


def main():
    # === SCHEDULER ===
    log("📅 Menunggu jadwal harian...")
    wait_daily()

    log("⏰ Mengecek jam emas...")
    wait_for_golden_hour()

    # === START DRIVER ===
    driver = start_driver()

    try:
        log("🌐 Membuka halaman produk...")
        driver.get(PRODUCT_URL)
        time.sleep(6)

        close_all_popups(driver)

        # === TASK MARKETING ===
        log("🚀 Mulai auto push produk")
        push_products(driver)

        log("👀 Mulai view booster")
        boost_views(driver)

        log("💬 Mulai auto chat pembeli")
        auto_chat(driver)

        log("🤝 Engage kompetitor")
        engage_competitor(driver, COMPETITOR_URL)

        log("🎉 Semua task jam emas selesai")

    except KeyboardInterrupt:
        log("⛔ Program dihentikan manual")

    except Exception as e:
        log(f"❌ Error: {str(e)[:120]}")

    finally:
        log("👋 Program selesai, browser ditutup")
        driver.quit()


if __name__ == "__main__":
    main()
