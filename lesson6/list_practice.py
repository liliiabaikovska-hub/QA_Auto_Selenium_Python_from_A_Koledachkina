from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
from selenium.webdriver.common.by import By

service = Service(executable_path=ChromeDriverManager().install())

driver = webdriver.Chrome(service=service)

driver.get("https://www.wikipedia.org/")



(driver.find_elements("class name","link-box"))[1].click()
driver.back()
driver.find_element("id", "js-link-box-en").click()
time.sleep(2)
driver.back()
time.sleep(2)
(driver.find_elements("class name","link-box"))[1].click()
driver.back()
time.sleep(2)
driver.find_element("tag name", "small").click()
time.sleep(2)
