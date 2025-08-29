import time
from selenium.webdriver.common.by import By
import pytest

class Login:
    def __init__(self, driver):
        self.driver = driver

    def login(self):
        time.sleep(1)

        self.driver.find_element(By.XPATH, "//a[@title='My Account']").click()
        time.sleep(1)

        self.driver.find_element(By.XPATH, "//ul[@class='dropdown-menu dropdown-menu-right']//a[contains(text(),'Login')]").click()
        time.sleep(1)

        self.driver.find_element(By.ID, "input-email").send_keys(self.email)
        time.sleep(1)
        self.driver.find_element(By.ID, "input-password").send_keys(self.password)
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@value='Login']").click()
        time.sleep(1)


