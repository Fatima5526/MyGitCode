from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.google.com")
driver.maximize_window()
input("Press enter to continue...")

# Let's write a code to add 2 Numbers
num1 = float (input("Enter first number: "))
num2 = float (input("Enter second number: "))

#Add 2 numbers
Sum = num1 + num2

#Print the result of 2 number Sum
print("The sum is: ", Sum)

