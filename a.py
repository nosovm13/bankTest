from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.common.exceptions import TimeoutException
import time

USER_DATA_DIR = r"C:\Users\Robert\AppData\Local\Google\Chrome\User Data"
PROFILE_NAME = "Default"        # или "Profile 1", "Profile 2", см. chrome://version

opts = Options()
opts.add_argument(f"--user-data-dir={USER_DATA_DIR}")
opts.add_argument(f"--profile-directory={PROFILE_NAME}")


try: 
    link = "http://demo.guru99.com/V4/"
    browser = webdriver.Chrome(service=Service(), options=opts)
    browser.get(link)

    browser.find_element(By.NAME, "uid").send_keys("mngr631044")
    browser.find_element(By.NAME, "password").send_keys("unuhEju")

    browser.find_element(By.NAME, "btnLogin").click()
  
    WebDriverWait(browser, 3).until(expected_conditions.title_is("Guru99 Bank Manager HomePage"))
    print("✅Good")

    

finally:
    time.sleep(1)
    browser.quit()