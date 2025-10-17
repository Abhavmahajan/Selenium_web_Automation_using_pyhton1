from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import random

# Configure Chrome options
options = Options()
options.add_experimental_option("detach", True)  # Keep browser open
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
options.add_argument("--disable-blink-features=AutomationControlled")  # Removes Selenium fingerprint


ser = Service("chromedriver.exe")

dervier = webdriver.Chrome(service = ser, options = options)

dervier.maximize_window() 

time.sleep(random.uniform(1.4, 3))

dervier.get("https://www.wish.com/~/baby-gear/baby-mobiles")

time.sleep(2)


old_height = dervier.execute_script("return document.body.scrollHeight")

print(old_height, "----------old height")

print("------> loading start...........")
counter = 1

while True:
    print(counter, "scrollerrrrrrrrrrrrrrrr.......")

    dervier.execute_script("window.scroll(0, document.body.scrollHeight)")

    time.sleep(2)

    new_height = dervier.execute_script("return document.body.scrollHeight")

    print("new neight-------.", new_height)


    counter = counter + 1

    old_height = new_height

    if old_height == new_height:
        break

html = dervier.page_source

with open("wish_kids_toys.html", "w", encoding = "utf-8") as f:
    f.write(html)