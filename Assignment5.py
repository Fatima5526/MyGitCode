from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
#driver.get("https://www.saucedemo.com/")

#FindElementByID
# driver.find_element(By.ID,"user-name").send_keys("standard_user")

#FindElementByName
# driver.find_element(By.NAME,"user-name").send_keys("standard_user")

#FindElementByClassName
# driver.find_element(By.CLASS_NAME,"input_error form_input")

#FindElementByXPath
# driver.find_element(By.XPATH,"//input[@id='user-name']").send_keys("standard_user")

#FindElementbyCSSSelector
# driver.find_element(By.CSS_SELECTOR,"#password").send_keys("secret_sauce")
# driver.find_element(By.CSS_SELECTOR,"#login-button").click()

# #FindElementByLink
# # driver.get("http://the-internet.herokuapp.com/")
# driver.find_element(By.LINK_TEXT,"A/B Testing").click()
#
# #FindElementByPartialLinkText
# driver.find_element(By.PARTIAL_LINK_TEXT,"Add/Remove Elements").click()

#-----------------------------------------------------------------------------------------------

#Assignment 5

#XPATH
#driver.get("https://demo.applitools.com/app.html")                                       #Access the webpage
#driver.find_element(By.XPATH,"//span[normalize-space()='Add Account']").click()    #Clicking on web element using Xpath

#CSS Selector

#driver.get("https://demo.applitools.com/app.html")                                     #Access the webpage
#driver.find_element(By.CSS_SELECTOR,".btn.btn-success.btn-sm").click()           #clicking on button using Css Selector


#Finding Element using Absolute XPath
#driver.get("https://demoqa.com/")
#driver.find_element(By.XPATH,"/html[1]/body[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[3]/h5[1]").click()

#Finding Element using Relative XPath
#driver.find_element(By.XPATH,"//h5[normalize-space()='Elements']").click()


#-----------------------------------------------------------------

#ID Selector
#driver.get("https://demoqa.com/text-box")
#driver.find_element(By.CSS_SELECTOR,"#userName").click()

#class Selector
#driver.get("https://demoqa.com/checkbox")
#driver.find_element(By.CSS_SELECTOR,".rct-title").click()


#Attribute Selector
#driver.get("https://demoqa.com/automation-practice-form")
#driver.find_element(By.CSS_SELECTOR,'[value="07 Aug 2025"]').click()

#Combining ID,Class and Attribute CSS Selectors
driver.get("https://demoqa.com/automation-practice-form")
driver.find_element(By.CSS_SELECTOR, "input.form-control[placeholder='First Name']").click()





























input("Press enter to continue...")