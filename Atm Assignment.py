usernameInBank = "abuhurairah"
pinInBank = "0001"
accBalanceInBank = 50000

username = input("Enter your username: ")
if usernameInBank == username:
    pin = input("Enter your pin: ")
    if pinInBank == pin:
        print("Login Successful")
        print("Welcome", username)
        print("Please Select one option from the following:\n1. Check Balance\n2. Cash Withdraw\n3. Fast Cash\n\nNOTE: Please enter the number for the task you want to perform.")
        option = input("Enter your option: ")
        
        match option:
            case "1":
                print("Your current account balance is", accBalanceInBank)
            
            case "2":
                withdraw = input("Enter the amount you want to withdraw: ")
                withdraw = int(withdraw)
                if withdraw <= accBalanceInBank:
                    accBalanceInBank -= withdraw
                    print("Withdrawal successful!")
                    print("Your remaining account balance is:", accBalanceInBank)
                else:
                    print("Insufficient balance!")
            
            case "3":
                print("Fast Cash options: 1000, \t2000, \n5000, \t10000")
                fastCash = int(input("Enter amount for Fast Cash: "))
                if fastCash <= accBalanceInBank:
                    accBalanceInBank -= fastCash
                    print("Fast Cash successful!")
                    print("Your remaining account balance is:", accBalanceInBank)
                else:
                    print("Insufficient balance!")
            
            case _:
                print("Invalid option")
    else:
        print("Invalid pin")
else:
    print("Invalid Username")
