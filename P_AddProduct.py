from selenium.webdriver.common.by import By
import time

class AddProduct:
    def __init__(self, driver):
        self.driver = driver

    def product(self):

        #View Product Details
        self.driver.find_element(By.XPATH, "//ul[@class='nav navbar-nav']//a[contains(text(),'Phones & PDAs')]").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//div[@class='image']//img[@title='iPhone']").click()
        time.sleep(1)

        #Click Add To Cart Button
        self.driver.find_element(By.XPATH, "//button[@id='button-cart']").click()
        time.sleep(1)


