import random, time

def human_delay(min_s=1.2, max_s=3.5):
    time.sleep(random.uniform(min_s, max_s))

def random_scroll(driver):
    height = driver.execute_script("return document.body.scrollHeight")
    pos = random.randint(0, height)
    driver.execute_script(f"window.scrollTo(0, {pos});")
