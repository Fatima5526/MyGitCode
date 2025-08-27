import pytest
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

#------------------------------------------------------#
#@pytest.mark.skip(reason="not implemented")
#def test_openbrowser():
#    driver.get("https://demoqa.com/automation-practice-form")

#-----------------------------------------------------#
#def add (a,b):
#    return a+b
#def test_add():
#    print(add(1,2))

#-----------------------------------------------------#
#def sub(a,b):
#    return a-b

#@pytest.mark.xfail(reason="There is a known bug")
#def test_sub():
#    print(sub(1,2))

#----------------------------------------------------#
#@pytest.mark.smoke()
#def test_smoke():
#    print("Smoke test is running")

#---------------------------------------------------#
#@pytest.mark.regression()
#def test_regression():
#    print("Regression test is running")

#--------------------------------------------------------#

#@pytest.mark.parametrize("name",["Fatima","Ali","Sana"])
#def test_parameterize(name):
#    print(f"Testing {name}")
#Assignment7

# Write and Run Your First Pytest Script

#def test_dropdown():
#    driver.get("https://demoqa.com/select-menu")
#    dropdown =Select(driver.find_element(By.ID,"oldSelectMenu"))
#    driver.implicitly_wait(10)
#    dropdown.select_by_visible_text("Voilet")


# Compare Pytest with Unittest and TestNG

# Describe Pytest Markers & Their Use

# Skip Marker
@pytest.mark.skip(reason="not implemented")
def test_openbrowser():
    driver.get("https://demoqa.com/automation-practice-form")

# xFail Marker

def divide (a,b):
    return a/b
@pytest.mark.xfail(reason="Known bug: Division by zero is not handled gracefully.")
def test_divide():
    print(divide(10,0))

# Smoke Marker
@pytest.mark.smoke()
def test_application_startup():
    print("Attempting to start application...")

# Regression Marker
@pytest.mark.regression()
def test_data_loading():
    print("Loading data...")
    data = [1, 2, 3]  # Example data
    print(f"Data loaded: {data}")

# Parameterize Marker

@pytest.mark.parametrize("valid_number", [1, 2, 3, 4])
def test_division_by_valid_numbers(valid_number):
    result = 10 / valid_number


# How to execute file through terminal
# Go to the terminal and run a command pytest Assignment7.py






