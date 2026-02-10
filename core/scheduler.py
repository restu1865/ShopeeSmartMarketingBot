import time
from datetime import datetime

GOLDEN_HOURS = [
    (8, 10),
    (12, 13),
    (19, 22)
]

def is_golden_hour():
    now = datetime.now().hour
    for start, end in GOLDEN_HOURS:
        if start <= now < end:
            return True
    return False

def wait_for_golden_hour():
    print("⏳ Menunggu jam emas...")
    while not is_golden_hour():
        time.sleep(60)
    print("🔥 Jam emas aktif!")
