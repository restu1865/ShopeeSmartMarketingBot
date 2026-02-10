import time, random
from selenium.webdriver.common.by import By
from utils.logger import log

TEMPLATES = [
    "Halo kak 👋 Terima kasih sudah chat. Ada yang bisa kami bantu?",
    "Halo kak 😊 Silakan tanya ya, kami respon secepatnya.",
    "Hai kak 👋 Jika butuh info produk, boleh ditanyakan."
]

def auto_chat(driver, limit=3):
    log("💬 Auto chat aktif")

    chats = driver.find_elements(By.XPATH, "//div[@role='row']")
    for i, chat in enumerate(chats[:limit], 1):
        try:
            chat.click()
            time.sleep(random.uniform(2, 4))

            input_box = driver.find_element(By.XPATH, "//textarea")
            msg = random.choice(TEMPLATES)
            input_box.send_keys(msg)

            send_btn = driver.find_element(By.XPATH, "//button[.//span[text()='Kirim']]")
            send_btn.click()

            log(f"Chat #{i} terkirim")
            time.sleep(random.uniform(10, 20))
        except:
            log(f"Chat #{i} dilewati")
