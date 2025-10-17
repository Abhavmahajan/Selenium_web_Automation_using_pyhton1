from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

sevrs = Service("chromedriver.exe")

driver = webdriver.Chrome(service = sevrs)

time.sleep(1)

driver.get("http://google.com")

user_inp = driver.find_element(by = By.XPATH, value = "/html/body/div[2]/div[4]/form/div[1]/div[1]/div[1]/div[1]/div[2]/textarea")

time.sleep(2)
user_inp.send_keys("theagleye")

time.sleep(1)

user_inp.send_keys(Keys.ENTER)




input("Enter any key to quit...")

driver.quit()