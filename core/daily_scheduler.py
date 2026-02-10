import time
from datetime import datetime

RUN_HOURS = [8, 12, 19]

def wait_daily():
    print("📅 Scheduler harian aktif")
    while True:
        now = datetime.now()
        if now.hour in RUN_HOURS and now.minute == 0:
            return
        time.sleep(30)
