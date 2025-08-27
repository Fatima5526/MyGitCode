import time

from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

class Product:
    def __init__(self, driver):
          self.driver = driver

    def add_product(self):
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//div[@id='tbodyid']//div[1]//div[1]//a[1]//img[1]").click()
        time.sleep(5)
        self.driver.find_element(By.XPATH,"//a[normalize-space()='Add to cart']").click()
        time.sleep(3)
        alert = Alert(self.driver)
        alert.accept()
        time.sleep(3)