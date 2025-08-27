import time
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

class Checkout:
    def __init__(self, driver):
        self.driver = driver

    def place_order(self):
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//a[normalize-space()='Cart']").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//button[normalize-space()='Place Order']").click()
        time.sleep(3)

        #Fill out the Place Order Form
        self.driver.find_element(By.ID,"name").send_keys("Nancy")
        time.sleep(1)
        self.driver.find_element(By.ID, "country").send_keys("USA")
        time.sleep(1)
        self.driver.find_element(By.ID, "city").send_keys("New York")
        time.sleep(1)
        self.driver.find_element(By.ID, "card").send_keys("4242424242424242")
        time.sleep(1)
        self.driver.find_element(By.ID, "month").send_keys("02")
        time.sleep(1)
        self.driver.find_element(By.ID, "year").send_keys("2035")
        time.sleep(1)
        self.driver.find_element(By.XPATH,"//button[normalize-space()='Purchase']").click()
        time.sleep(3)

        #Check Confirmation Popup
        confirmed = self.driver.find_element(By.XPATH, "//h2[normalize-space()='Thank you for your purchase!']").text
        self.driver.find_element(By.XPATH, "//button[normalize-space()='OK']").click()
        print("Order Confirmed:", confirmed)
        time.sleep(1)
        self.driver.close()


