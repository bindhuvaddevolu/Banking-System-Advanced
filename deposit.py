import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s-] - %(message)s"
)
#users_table
users_table = {12345:["Bindu","himabindhuvaddevolu@gmail.com", 10000]
               ,123456:["hima","bindhuvaddedvolu@gmail.com",3000]}
# deposit function
def deposit(user_name:int):
    lg.info("user in deposit page")
    if user_name in users_table:
        amount = users_table[user_name][2]
        deposit_amount = int(input("Please enter deposit amount: "))
        if user_name in users_table:
            users_table[user_name][2] += deposit_amount
            lg.info(f" {deposit_amount} deposits successful and current balance is {users_table[user_name]}") 
            print(f" {deposit_amount} deposits successful and current balance is {users_table[user_name]}")
        else:
            lg.warning("User not found")
            print("User not found")