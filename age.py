try:
    age = int(input("Please Enter your age: "))
    print("Te age you entered is: ", age)

except ValueError as ex:
    print("Exception: ", ex)