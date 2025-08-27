import pytest
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v136.debugger import resume
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

class Navigation:
      def open_site(self):
          driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
          driver.get("https://www.demoblaze.com/index.html")
          driver.implicitly_wait(1000)
          return driver