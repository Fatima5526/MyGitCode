from selenium.webdriver.common.by import By
import time

class Store:
    def __init__(self, driver):
        self.driver = driver

    def dashboard(self):

        time.sleep(2)
        self.driver.find_element(By.XPATH, "//ul[@class='nav navbar-nav']//a[contains(text(),'Phones & PDAs')]").click()
        time.sleep(1)

        self.driver.find_element(By.XPATH, "//a[@title='My Account']").click()
        time.sleep(1)

        self.driver.find_element(By.XPATH, "//ul[@class='dropdown-menu dropdown-menu-right']//a[contains(text(),'Logout')]").click()
        time.sleep(1)
        