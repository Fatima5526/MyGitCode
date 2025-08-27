
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

#Dropdowns
#driver.get("https://the-internet.herokuapp.com/dropdown")
#dropdown =Select(driver.find_element(By.ID,"dropdown"))
#driver.implicitly_wait(10)
#dropdown.select_by_visible_text("Option 2")


#Checkboxes
#driver.get("https://the-internet.herokuapp.com/checkboxes")
#checkbox = driver.find_element(By.XPATH,"//input[1]")
#checkbox.click()

#Toggle Buttons
#driver.get("https://www.w3schools.com/howto/howto_css_switch.asp")
#toggle = driver.find_element(By.XPATH,"//label[@class='switch w3-margin-right']//div[@class='slider round']")
#toggle.click()

#Screenshot
#driver.save_screenshot("screenshot.png")

#Web Scroll
#driver.get("https://the-internet.herokuapp.com")
#driver.execute_script("window.scrollTo(0, 200);")


#Explicit wait
#driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
#start = driver.find_element(By.CSS_SELECTOR, "div[id='start'] button")
#start.click()
#print("Start start button!... waiting for the next text which is Hello World!")
#hello = WebDriverWait(driver, 10).until(
#    EC.visibility_of_element_located((By.ID,"finish"))
#)
#print("Text appears!", hello.text)




#-------------------------------------------------------------------------
 #Assignment 6

# Please explain the types of wait and write one coding example

#Implicit Wait
#driver.get("https://demoqa.com/automation-practice-form")
#driver.implicitly_wait(20)
#driver.find_element(By.XPATH, "//input[@id='userEmail']").send_keys("test@test.com")

#Explicit Wait
#driver.get("https://demoqa.com/automation-practice-form")
#element = WebDriverWait(driver,15).until(
#   EC.visibility_of_element_located((By.ID, "submit"))
#)
#print("Explicit Wait")


# Take screenshot of below given link and attach ss of the saved screenshot

#Screenshot
#driver.get("https://example.com/")
#driver.save_screenshot("Capture.png")

# How to handle dropdown , checkboxes please write any example

#Dropdown
#driver.get("https://demoqa.com/select-menu")
#dropdown =Select(driver.find_element(By.ID,"oldSelectMenu"))
#driver.implicitly_wait(10)
#dropdown.select_by_visible_text("Voilet")

#Checkboxes
#driver.get("https://demoqa.com/checkbox")
#checkbox = driver.find_element(By.XPATH,"//span[@class='rct-title']")
#checkbox.click()


#How to scroll the website , please write code for the given link.
#Page Scroll
driver.get("https://demoqa.com/automation-practice-form")
driver.execute_script("window.scrollTo(0, 200);")
















input("Press enter to continue...")

