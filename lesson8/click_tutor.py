import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)



driver.get("https://the-internet.herokuapp.com/status_codes")

links_a = driver.find_elements(By.XPATH, "//li")

time.sleep(2)

for i in range(len(links_a)):
    links = driver.find_elements(By.XPATH,"//li/a" )
    links[i].click()
    time.sleep(3)
    driver.back()
    time.sleep(1)
