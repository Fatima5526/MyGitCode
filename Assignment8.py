import pytest
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v136.debugger import resume
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Fixtures
# Fixture plus text example

@pytest.fixture()
def hello_name():
    data = {"Name":"Fatima"}
    yield data
    print("Tearing down: Using this data in upcoming tests")

def test_fixture1(hello_name):
    print("Test case 1", hello_name["Name"])

def test_fixture2(hello_name):
    print("Test case 2", hello_name["Name"])

# Fixture plus parameterization example

@pytest.fixture(params=[2,4,6])
def sampledata(request):
    return request.param

def test_multiplication(sampledata):
    result = sampledata*2
    print(f"result", result)

# Assertion - Equal

def test_addition():
    a = 1
    b = 2
    assert a + b == 3

def test_subtraction():
    a = 3
    b = 2
    assert a - b != 1

#Boolean Assertion
def test_positive_number():
    num = -5
    assert num > 0

# Membership Assertion

def test_fruits():
    fruits = ["apple", "banana", "cherry"]
    assert "mango" in fruits

def test_length():
    items = [1, 2,3]
    assert len(items) == 4

# Multiply Assertion

def test_multiply():
     num =5
     assert num>0
     assert num%2 == 0
     assert isinstance(num,int)



#---------------------------------------------------------------#

#Assignment

#Fixture with Parameterization

@pytest.fixture(params=[1,2,3,4,5,6,7,8,9,10])
def number (request):
    return request.param
def test_table(number):
    result = number % 2 == 0
    table = number * 2
    print(f"2 x {number} = {table} -- Result", result)


#Assertion Examples

#Example 1

def test_average():
    numbers = [5, 10, 15, 20, 25, 30]
    assert len(numbers) > 0
    total = sum(numbers)
    avg = total / len(numbers)
    expected_avg = 17.5
    assert avg == expected_avg
    print(f"Expected Average", {expected_avg},"Actual Average", {avg})

# Example 2
def test_square():
    value = 5
    result = value * value
    assert value > 0
    assert result == 25

# Example 3

def test_collections():
    text = "hello world"
    assert len(text) == 11
    assert "hello" in text






