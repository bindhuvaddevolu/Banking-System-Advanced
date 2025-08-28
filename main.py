from balance import balance
from withdraw import withdraw
from transfer import transfer
from deposit import deposit
from exit_fun import exit_fun
import history
import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s-] - %(message)s"
)
# total operations
operations = (
    "1. Balance\n",
    "2. withdraw\n",
    "3. deposit\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Exit\n"
)
# account table
account_table = {12345:6789,
                 123456:6789
                 }

#users_table
users_table = {12345:["Bindu","himabindhuvaddevolu@gmail.com", 10000]
               ,123456:["hima","bindhuvaddedvolu@gmail.com",3000]}

# Checking valid user
def valid_user(user_name:int,password:int):
    lg.debug("User in login page")
    if user_name in account_table:
        if account_table[user_name] == password:
            lg.info("User successfully logined")
            return True
        else:
            lg.warning("Please check yourlogin credentials")
            return False
    else:
        lg.warning("Please check your login credentials")
        return False
# chooseoperation function 
def choose_operation(account_no,choice):
    lg.info(f"Selected operation is-{operations[choice-1]}")
    val = False
    if choice==1:
        balance(user_name=account_no)
    elif choice== 2:
        withdraw(user_name=account_no)
    elif choice== 3:
        deposit(user_name=account_no)
    elif choice== 4:
        transfer(user_name=account_no)
    elif choice== 5:
        history(user_name=account_no)
    elif choice== 6:
        val = exit_fun()
    else:
        print("Please select between(1-6)")
    if val:
        return val
if __name__ == "__main__":
    print("Welcome to the online codegnan Banking")
    lg.info("Welcome to the online codegnan Banking")
    account_no = int(input("Please, enter account number: "))
    pin = int(input("Please, enter pin number: "))
    lg.info(f"User credentials are {account_no} and {pin}")
    while True:
        if valid_user(user_name=account_no,password=pin):
            print(*operations)
            lg.info(operations)
            choice = int(input("Please select operation (1-6): "))
            exit_fun_val = choose_operation(account_no=account_no, choice=choice)
            if exit_fun_val:
                break
        else:
            lg.warning("User not found, please check with your login credentials")
            print("User not found, please check with your login credentials")
            break
    
    
    

