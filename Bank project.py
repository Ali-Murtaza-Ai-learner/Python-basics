user_name_inBank="Ali"
pin_inBank =1235
balance=10000
username=input("Enter Username:")
if user_name_inBank==username:
  print("Welcome",username)
else:
  print("You entered wrong username")  
pin=int(input("Enter Your 4 digit Pin:"))
if pin_inBank==pin:  
    print("Login Successfull")
else:
  print("Wrong pin") 