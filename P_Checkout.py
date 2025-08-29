from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

class Checkout:
    def __init__(self, driver):
        self.driver = driver

    def place_order(self):

        #Billing Details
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
        country_list =Select(self.driver.find_element(By.ID,"input-payment-country"))
        self.driver.implicitly_wait(10)
        country_list.select_by_visible_text("United States")
        time.sleep(1)
        state_list = Select(self.driver.find_element(By.ID, "input-payment-zone"))
        self.driver.implicitly_wait(10)
        state_list.select_by_visible_text("California")
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@id='button-payment-address']").click()
        time.sleep(2)

        #Delivery Details
        self.driver.find_element(By.XPATH, "//input[@id='button-shipping-address']").click()
        time.sleep(2)

        #Delivery Method
        self.driver.find_element(By.XPATH, "//input[@id='button-shipping-method']").click()
        time.sleep(2)

        #Payment Method
        self.driver.find_element(By.XPATH, "//input[@name='agree']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@id='button-payment-method']").click()
        time.sleep(2)

        #Confirm Order
        self.driver.find_element(By.XPATH, "//input[@id='button-confirm']").click()
        time.sleep(2)

        #Order Placed Successfully
        self.driver.find_element(By.XPATH, "//a[normalize-space()='Continue']").click()
        time.sleep(1)
        print("Order placed successfully!")
