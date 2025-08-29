
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import random

class SignUp:
    def __init__(self, driver):
        self.driver = driver
        #self.rand_num = random.randint(1, 100)
        #self.email = f"fatima.jamil{self.rand_num}@gmail.com"
        #self.password = 'Qwerty123@'

    def register(self):

        self.driver.find_element(By.XPATH, "//a[@title='My Account']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//a[normalize-space()='Register']").click()
        time.sleep(1)

        #Filling Out Registration Form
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
        self.driver.find_element(By.XPATH,"//input[@name='agree']").click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@value='Continue']").click()

        chrome_options = Options()
        chrome_options.add_argument('--disable-notifications')

        time.sleep(5)

        self.driver.find_element(By.XPATH, "//a[normalize-space()='Continue']").click()
        time.sleep(1)











