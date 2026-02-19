import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()
driver.get('https://hyperskill.org/tracks')

# APP
APP = ('xpath', '//div[@id="app"]')
driver.find_element(*APP)
FLEX = ('xpath', '//div[contains(@class, "!flex")]')
driver.find_element(*FLEX)

# Header
HEADER = ('xpath', '//header')
time.sleep(3)
driver.find_element(*HEADER)
NAV = ('xpath', HEADER[1] + '/nav')
driver.find_element(*NAV)
MX_AUTO = ('xpath', '(' + NAV[1] + '/div)[1]')  # Это для разнообразия
driver.find_element(*MX_AUTO)
UL_NAV = ('xpath', '//ul[@class="navbar-nav"]')
driver.find_element(*UL_NAV)
LI_NAV = ('xpath', '//li[@click-event-target="main"]')
driver.find_element(*LI_NAV)
LOGO = ('xpath', '//a[@data-component-name="BLink" and @href="/"]')
driver.find_element(*LOGO)
NAV_COLLAPSE = ('xpath', '//div[@id="nav-collapse"]')
driver.find_element(*NAV_COLLAPSE)
EXPLORE = ('xpath', '//a[text()=" Explore "]')
driver.find_element(*EXPLORE).click()
time.sleep(1)
ALL_COURSES = ('xpath', '//a[@href="/categories/8"]')
driver.find_element(*ALL_COURSES).click()
SIGN_IN = ('xpath', '//button/span[(text()=" Sign in ")]')
driver.find_element(*SIGN_IN)
START = ('xpath', '//button/span[(text()=" Start for free ")]')
driver.find_element(*START)

# Main
MAIN = ('xpath', '//main[@id="main"]')
driver.find_element(*MAIN)
PROJECTS = ('xpath', MAIN[1] + '//a[@href="#projects"]')
driver.find_element(*PROJECTS)
COURSES = ('xpath', MAIN[1] + '//a[@href="#courses"]')
driver.find_element(*COURSES)
SWITCH = ('xpath', MAIN[1] + '//span[contains(@class, "mousewheel")]')
driver.find_element(*SWITCH)
SELECT_A_PROJECT = ('xpath', '//h2[@id="projects"]')
driver.find_element(*SELECT_A_PROJECT)
PYTHON = ('xpath', MAIN[1] + '//a[@click-event-target="python"]')
driver.find_element(*PYTHON)
ZOO = ('xpath', MAIN[1] + '//a[@href="/projects/98"]')
driver.find_element(*ZOO)
QUOTE = ('xpath', "//*[local-name()='svg']/*[local-name()='g']")  # Получить svg
driver.find_element(*QUOTE)
STARS = ('xpath', '//div[@aria-label="5 stars"]')
driver.find_element(*STARS)
SUPER = ('xpath', STARS[1] + '/following-sibling::a')  # Получить следующего соседа
driver.find_element(*SUPER)
FEEDBACK = ('xpath', SUPER[1] + '/following-sibling::div')  # Получить следующего соседа
feedback_text = driver.find_element(*FEEDBACK).text  # Текст отзыва
print(feedback_text)
USER = ('xpath', '//div[@class="font-medium"]')
driver.find_element(*USER)
SELECT_A_COURSE = ('xpath', '//h2[@id="courses"]')
driver.find_element(*SELECT_A_COURSE)
time.sleep(1)
SELECT_PYTHON = ('xpath', '//a[@href="/courses?category=1"]')
driver.find_element(*SELECT_PYTHON).click()
DJANGO_COURSE = ('xpath', '//div[@style="order: 4;"]/a[@class="reset-link-styles"]')
driver.find_element(*DJANGO_COURSE)

# Footer
FOOTER = ('xpath', '//footer')
driver.find_element(*FOOTER)
FOOTER_NAV = ('xpath', FOOTER[1] + '/nav')
HELP = ('xpath', '//a[@click-event-target="help-center"]')
driver.find_element(*HELP)
SUPPORT = ('xpath', HELP[1] + '/preceding-sibling::div')  # Получить предыдущего соседа
print(driver.find_element(*SUPPORT).text)