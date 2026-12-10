#Question: Write a Python program to divide two numbers and handle ValueError and ZeroDivisionError.
try:
    a = int(input("Enter you input:"))
    b = int (input("Enter you input:"))
    result = a/b
    print("result:", result)
except ValueError:
    print("please inter valid number!")
except ZeroDivisionError:
    print("cannot divide by zero!")
finally:
    print("program completed!")        