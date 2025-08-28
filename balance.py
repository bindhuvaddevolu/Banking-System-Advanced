import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s-] - %(message)s"
)
#users_table
users_table = {12345:["Bindu","himabindhuvaddevolu@gmail.com", 10000]
               ,123456:["hima","bindhuvaddedvolu@gmail.com",3000]}
# balance function
def balance(user_name):
    lg.info("user in balance page")
    if user_name in users_table:
        amount = users_table[user_name][2]
        lg.info(f"{user_name} user current balance is {amount}")
        print(f"{user_name} user current balance is {amount}")
    else:
        lg.warning("User not found")
        print("User not found") 