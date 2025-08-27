# Create an array of 10 and print the items without for loop.

"""a = [1,2,3,4,5,6,7,8,9,10]
print(a)"""

#Difference b/w array and array list with code example.
#Array
"""array = [1,2,3]
print(array[1])"""

#Array_List
"""arr_list = []
arr_list.append(20)
arr_list.append(30)
arr_list.append(40)
print(arr_list)"""

#Write a program that print any string in reverse order.
"""str = "My cat name is Momo"
print(str[::-1])"""

#What is the purposes of exception handling , Give coding example
"""try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    result = num1 / num2
    print("Result: ", result)
except ZeroDivisionError:
    print("You can't divide by zero")
except ValueError:
    print("ValueError")"""

#What are the purposes of continue and break statements in Python? Provide coding examples to illustrate their use.

for num in range(1,20):
    if num % 2 == 0:
        continue
    if num == 15:
        break
    print(num)
