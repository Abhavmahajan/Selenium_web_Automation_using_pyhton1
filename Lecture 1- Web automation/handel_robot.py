from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time
import random

# Configure Chrome options
options = Options()
options.add_experimental_option("detach", True)  # Keep browser open
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
options.add_argument("--disable-blink-features=AutomationControlled")  # Removes Selenium fingerprint

ser = Service("chromedriver.exe")
driver = webdriver.Chrome(service = ser, options = options)


driver.get("http://google.com")

time.sleep(random.uniform(1.5, 2.5))

serch_box = driver.find_element(by = By.NAME, value = "q")

time.sleep(random.uniform(1.5, 2.5))

word = "theagleye blogs"

for i in word:
    serch_box.send_keys(i)
    time.sleep(random.uniform(0.1, 0.3))

time.sleep(random.uniform(2, 4))

serch_box.send_keys(Keys.ENTER)

time.sleep(random.uniform(2, 4))

link = driver.find_element(by = By.XPATH, value = "/html/body/div[3]/div/div[12]/div/div[2]/div[2]/div/div/div[3]/div/div/div/div[1]/div/div/span/a")
link.click()

time.sleep(random.uniform(2, 4))

link2 = driver.find_element(by = By.XPATH, value = "/html/body/div[2]/div[2]/div[1]/a")
link2.click()

# serch_box.send_keys("theagleye blogs")







input("press any key to quit")
driver.quit()