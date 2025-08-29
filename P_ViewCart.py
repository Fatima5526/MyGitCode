from selenium.webdriver.common.by import By
import time

class Cart:
    def __init__(self, driver):
        self.driver = driver

    def view_cart(self):

        time.sleep(2)
        self.driver.find_element(By.XPATH, "//button[@class='btn btn-inverse btn-block btn-lg dropdown-toggle']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH,"//strong[normalize-space()='View Cart']").click()
        time.sleep(1)
        self.driver.execute_script("window.scrollTo(0, 500);")
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//div[@class='pull-right']").click()
        time.sleep(1)