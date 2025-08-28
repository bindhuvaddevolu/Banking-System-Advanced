import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s-] - %(message)s"
)
#users_table
users_table = {12345:["Bindu","himabindhuvaddevolu@gmail.com", 10000]
               ,123456:["hima","bindhuvaddedvolu@gmail.com",3000]}
# withdraw function
def withdraw(user_name):
    lg.info("user in withdraw page")
    if user_name in users_table:
        amount = users_table[user_name][2]
        withdraw_amount = int(input("Please enter withdraw amount: "))
        if amount>= withdraw_amount:
            users_table[user_name][2] -= withdraw_amount
            lg.info(f" {withdraw_amount} withdraw successful and current balance is {users_table[user_name]}") 
            print(f" {withdraw_amount} withdraw successful and current balance is {users_table[user_name]}")
        else:
            lg.warning("Insufficient amount")
            print("Insufficient amount")