from P_Checkout import Checkout
from P_AddProduct import AddProduct
from P_Login import Login
from P_Navigation import OpenWebpage
from P_SignUp import SignUp
from P_StoreDashbaord import Store
from P_ViewCart import Cart
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import random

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

    def execute_steps(self, message):
        print(f"[MESSAGE] {message}")

class Complete(BaseClass):
    def __init__(self):
        super().__init__()
        self.rand_num = random.randint(1, 100)
        self.email = f"fatima.jamil{self.rand_num}@gmail.com"
        self.password = 'Qwerty123@'

    def run_complte_flow(self):
        nav = OpenWebpage()
        nav.webpage()

        signup = SignUp(self.driver)
        signup.register()

        account = Store(self.driver)
        account.dashboard()

        login = Login(self.driver)
        login.login()

        prod = AddProduct(self.driver)
        prod.product()

        cart = Cart(self.driver)
        cart.view_cart()

        order = Checkout(self.driver)
        order.place_order()

        self.driver.close()
if __name__ == "__main__":
    test = Complete()
    test.run_complte_flow()