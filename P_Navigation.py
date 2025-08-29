
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time


# ----------By Passing SSL Warnings------#
chrome_options = Options()
chrome_options.add_argument('--ignore-certificate-errors')
chrome_options.add_argument('--allow-insecure-localhost')
chrome_options.add_argument('--ignore-ssl-errors=yes')

#---------Base Class Setup (Inheritance Example -------#
class BaseClass:
    def __init__(self):
      self.driver = webdriver.Chrome(service=Service(), options=chrome_options)
      self.driver.implicitly_wait(10)
      self.driver.maximize_window()
      self.driver.implicitly_wait(5000)

#------ Navigation Class Inheriting Base Class ----- #
class OpenWebpage(BaseClass):

      #def __init__(self):
          #super().__init__()                #Inherite Constructor of Base class
          #self.rand_num = random.randint(1,100)
          #self.email = f"fatima.jamil{self.rand_num}@gmail.com"
          #self.password = 'Qwerty123@'

      def execute_steps(self,message):
          print(f"[MESSAGE] {message}")

      def webpage(self):
          # ----------By Passing SSL Warnings------#
          #chrome_options = Options()
          #chrome_options.add_argument('--ignore-certificate-errors')
          #chrome_options.add_argument('--allow-insecure-localhost')
          #chrome_options.add_argument('--ignore-ssl-errors=yes')
          #driver = webdriver.Chrome(options=chrome_options)
          #driver.implicitly_wait(10)
          self.execute_steps("Navigate to the Webpage")
          self.driver.get("https://opencart.abstracta.us/")
          time.sleep(1)
          #driver.maximize_window()
          #driver.implicitly_wait(5000)
          return self.driver
