#Create a variable of any 3 datatypes and print their values
"""x =3
print("The x is: ", x)

y = 3.14
print("The y is: ", y)

z = "Fatima"
print("The z is: ", z)"""

#What are the data types? Give example of each data type with code example.

"""num1 = 3
print("num1: ", num1, ", Datatype: ", type(num1))

num2 = 23.22
print("num2: ", num2, ", Datatype: ", type(num2))

num3 = "Fatima"
print("num3: ", num3, ", Datatype: ", type(num3))

num4 = False
print("num4: ", num4, ", Datatype: ", type(num4))

fruits = ["apple", "banana", "cherry"]
print("fruits: ", fruits, ", Datatype: ", type(fruits))

numbers = (10, 20, 30)
print("numbers: ", numbers, ", Datatype: ", type(numbers))

students = {"name":"Fatima", "age":"22"}
print("students: ", students, ", Datatype: ", type(students))

table = {2, 4, 6, 8}
print("table: ", table, ", Datatype: ", type(table))"""


#Write a program which Print table of 9 upto 10 using for loop
"""for i in range(1, 11):
    print("9 x ",i ," = ",i * 9)"""

#Write a program if user gives even number it print “qa jobs in lahore” and if user give odd number it prints “automation testing course."

"""number = int(input("Enter a number: "))
if number % 2 == 0:
    print("qa jobs in lahore")
else:
    print("automation testing course")"""

#Create a class and its object and create a method which displays “welcome to automation testing course” using class and object
"""class Automation:
    def __init__(self, welcome):
        self.welcome = welcome

statement = Automation("welcome to automation testing course")
print(statement.welcome)"""

#Write a program that applies inheritance concept and also add the comments that its “inheritance program”

#Parent Class
"""class Cars:
    def __init__(self, speed, mileage):     #Initialize methods (getter, setter)
        self.speed = speed
        self.mileage = mileage

    #function calling
    def display_info(self):
        print("Speed:", self.speed, "km/h","  Mileage:",self.mileage, "km/l")

#1st Child Class (Ferrari inherits from Cars)
class Ferrari(Cars):
    def __init__(self, speed, mileage):           #calling child class methods
        super().__init__(speed, mileage)          #calling parent class constructor

    def ferrari_info(self):
        self.display_info()                       #inherited method from Cars class

#2nd Child Class (BMW inherits from Cars)
class BMW(Cars):
    def __init__(self, speed, mileage):            #calling child class methods
        super().__init__(speed, mileage)           #calling parent class constructor

    def bmw_info(self):
        self.display_info()                        #inherited method from Cars class

"-- Ferrari Car Details --"
ferrari = Ferrari(400, 100)
ferrari.display_info()

"-- BMW Car Details --"
bmw = BMW(500, 90)
bmw.display_info()"""

#Write a program that applies polymorphism concept and also add the comments that its “polymorphism program”


"""print("\nPolymorphism Program\n")

class Bird:
    def move(self):
        #Base method that will be overridden by child classes
        print("-- Types of Birds -- ")

# Child class 1 - Overrides move() with flying behavior
class Crow(Bird):
    def move(self):
        #Overrides parent's move() with flying implementation
        print("Flying!")

# Child class 2 - Overrides move() with running behavior
class Peacock(Bird):
    def move(self):
        #Overrides parent's move() with running implementation
        print("Running!")

# Child class 1 - Overrides move() with swimming behavior
class Duck(Bird):
    def move(self):
        #Overrides parent's move() with swimming implementation
        print("Swimming!")

# Create list containing different bird types and calling them using for loop
b = [Bird(), Crow(), Peacock(), Duck()]
for m in b:
    m.move()"""

#Write a program that applies abstraction concept and also add the comments that its “abstraction program

"""from abc import abstractmethod, ABC       # Import required ABC tools

print("\nPolymorphism Program\n")

# Abstract Base Class (Cannot be instantiated directly)
class Birds(ABC):
    @abstractmethod
    #Abstract method that MUST be implemented by child classes
    def move(self):
        pass

class Crow(Birds):
    def move(self):
        #Implements the abstract move() method for flying birds
        print("Flying!")

class Duck(Birds):
    def move(self):
        #Implements the abstract move() method for swimming birds
        print("Swimming!")

c = Crow()
c.move()"""

#Write a program that applies Encapsulation concept and also add the comments that its “Encapsulation program”

print("\nEncapsulation Program\n")

class Cat:
    def __init__(self):
        #Private variable (not directly accessible outside class)
        self.__name = ""

    #Setter method - To set the name
    def setname(self, name):
        self.__name = name

    #Getter method - To accessed the name
    def getname(self, name):
        return self.__name

var = Cat()
var.setname("Momo")                    #Properly sets name through setter
print(var.getname(var))




























