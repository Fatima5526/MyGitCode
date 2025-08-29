import pytest
import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.select import Select
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


#driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))


# ----------By Passing SSL Warnings------#
chrome_options = Options()
chrome_options.add_argument('--ignore-certificate-errors')
chrome_options.add_argument('--allow-insecure-localhost')
chrome_options.add_argument('--ignore-ssl-errors=yes')

#---------Base Class Setup (Inheritance Example) -------#
class BaseClass:
    def __init__(self):
      self.driver = webdriver.Chrome(service=Service(), options=chrome_options)
      self.driver.implicitly_wait(10)
      self.driver.maximize_window()
      self.driver.implicitly_wait(5000)

    def execute_steps(self, message):
        print(f"[MESSAGE] {message}")

#----------- LiveWebsite Class extending BaseClass -----#
class LiveWebsite(BaseClass):
    def __init__(self):
        super().__init__()
        self.rand_num = random.randint(1, 100)
        self.email = f"fatima.jamil{self.rand_num}@gmail.com"
        self.password = 'Qwerty123@'

    #----------- Complete Website Workflow----#
    def modules(self):
        #self.driver = driver

        #--------Navigate to the Webpage-----------#
        self.execute_steps("Navigate to the Webpage")
        self.driver.get("https://opencart.abstracta.us/")
        time.sleep(1)

        #---------- Sign Up with New User ------------#
        self.execute_steps("Sign Up with New User")
        self.driver.find_element(By.XPATH, "//a[@title='My Account']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//a[normalize-space()='Register']").click()
        time.sleep(1)

        # Filling Out Registration Form
        self.driver.find_element(By.ID, "input-firstname").send_keys("Nancy")
        time.sleep(1)
        self.driver.find_element(By.ID, "input-lastname").send_keys("Joe")
        time.sleep(1)
        self.driver.find_element(By.ID, "input-email").send_keys(self.email)
        time.sleep(1)
        self.driver.find_element(By.ID, "input-telephone").send_keys("123456789")
        time.sleep(1)
        self.driver.find_element(By.ID, "input-password").send_keys(self.password)
        time.sleep(1)
        self.driver.find_element(By.ID, "input-confirm").send_keys(self.password)
        time.sleep(1)
        self.driver.execute_script("window.scrollTo(0, 500);")
        self.driver.find_element(By.XPATH, "//input[@name='agree']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@value='Continue']").click()

        chrome_options = Options()
        chrome_options.add_argument('--disable-notifications')

        time.sleep(5)
        self.driver.find_element(By.XPATH, "//a[normalize-space()='Continue']").click()
        time.sleep(1)

        #-------------- Dashboard -> Logout-------- #
        self.execute_steps("Visit Dashboard and then Logout ")

        time.sleep(2)
        self.driver.find_element(By.XPATH, "//ul[@class='nav navbar-nav']//a[contains(text(),'Phones & PDAs')]").click()
        time.sleep(1)

        self.driver.find_element(By.XPATH, "//a[@title='My Account']").click()
        time.sleep(1)

        self.driver.find_element(By.XPATH, "//ul[@class='dropdown-menu dropdown-menu-right']//a[contains(text(),'Logout')]").click()
        time.sleep(1)

        #----------------- Login ------------------ #
        self.execute_steps("User Login")
        time.sleep(1)

        self.driver.find_element(By.XPATH, "//a[@title='My Account']").click()
        time.sleep(1)

        self.driver.find_element(By.XPATH, "//ul[@class='dropdown-menu dropdown-menu-right']//a[contains(text(),'Login')]").click()
        time.sleep(1)

        # Fill out the Login Form
        self.driver.find_element(By.ID, "input-email").send_keys(self.email)
        time.sleep(1)
        self.driver.find_element(By.ID, "input-password").send_keys(self.password)
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@value='Login']").click()
        time.sleep(1)

        # ----------------- Add Product in Cart ------------------ #
        self.execute_steps("Add Product to the Cart")

        # View Product Details
        self.driver.find_element(By.XPATH, "//ul[@class='nav navbar-nav']//a[contains(text(),'Phones & PDAs')]").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//div[@class='image']//img[@title='iPhone']").click()
        time.sleep(1)

        # Click Add To Cart Button
        self.driver.find_element(By.XPATH, "//button[@id='button-cart']").click()
        time.sleep(1)

        # ----------------- View Cart ------------------ #
        self.execute_steps("View Product in the Cart")
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//button[@class='btn btn-inverse btn-block btn-lg dropdown-toggle']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//strong[normalize-space()='View Cart']").click()
        time.sleep(1)
        self.driver.execute_script("window.scrollTo(0, 500);")
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//div[@class='pull-right']").click()
        time.sleep(1)

        # ----------------- Checkout ------------------ #
        self.execute_steps("Checkout")
        # Billing Details
        self.driver.find_element(By.ID, "input-payment-firstname").send_keys("Nancy")
        time.sleep(1)
        self.driver.find_element(By.ID, "input-payment-lastname").send_keys("Joe")
        time.sleep(1)
        self.driver.find_element(By.ID, "input-payment-company").send_keys("Hair Ltd.")
        time.sleep(1)
        self.driver.find_element(By.ID, "input-payment-address-1").send_keys("Street 101")
        time.sleep(1)
        self.driver.find_element(By.ID, "input-payment-city").send_keys("California")
        time.sleep(1)
        self.driver.find_element(By.ID, "input-payment-postcode").send_keys("12345")
        time.sleep(1)
        country_list = Select(self.driver.find_element(By.ID, "input-payment-country"))
        self.driver.implicitly_wait(10)
        country_list.select_by_visible_text("United States")
        time.sleep(1)
        state_list = Select(self.driver.find_element(By.ID, "input-payment-zone"))
        self.driver.implicitly_wait(10)
        state_list.select_by_visible_text("California")
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@id='button-payment-address']").click()
        time.sleep(2)

        # Delivery Details
        self.driver.find_element(By.XPATH, "//input[@id='button-shipping-address']").click()
        time.sleep(2)

        # Delivery Method
        self.driver.find_element(By.XPATH, "//input[@id='button-shipping-method']").click()
        time.sleep(2)

        # Payment Method
        self.driver.find_element(By.XPATH, "//input[@name='agree']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@id='button-payment-method']").click()
        time.sleep(2)

        # Confirm Order
        self.driver.find_element(By.XPATH, "//input[@id='button-confirm']").click()
        time.sleep(2)

        # Order Placed Successfully
        self.driver.find_element(By.XPATH, "//a[normalize-space()='Continue']").click()
        time.sleep(1)
        print("Order placed successfully!")

        self.driver.quit()


# Calling Main Class
#if __name__ == '__main__':
#    test = LiveWebsite()
#    test.modules()

def test_website():
    test = LiveWebsite()
    test.modules()


