from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

service = Service(executable_path=ChromeDriverManager().install())

driver = webdriver.Chrome(service=service)

driver.get("https://vk.com/")
title = driver.title
print(title)
time.sleep(2)

driver.get("https://www.google.com/")
title2 = driver.title
print(title2)
time.sleep(2)

driver.back()
assert title == driver.title

driver.forward()
assert title2 == driver.title
time.sleep(2)


# url = driver.current_url
# print(f'URL = {url}')
#
# current_title = driver.title
# print(f'Заголовок - {current_title}')
# assert current_title==driver.title, "Не коректный заголовок страницы"
#
# assert url=="https://www.wikipedia.org/",'Ошибка в юрл'



