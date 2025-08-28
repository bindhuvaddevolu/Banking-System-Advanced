import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s-] - %(message)s"
)
#users_table
users_table = {12345:["Bindu","himabindhuvaddevolu@gmail.com", 10000]
               ,123456:["hima","bindhuvaddedvolu@gmail.com",3000]}
# transfer function
def transfer(user_name):
    lg.debug("user in transfer page")
    receiver_account = int(input("Enter Receiver account number: "))
    amount = int(input("Enter amount : "))
    lg.info(f"receiver account is {receiver_account} and amount is {amount}")
    current_amount = users_table[user_name][2]
    if receiver_account in users_table:
        if current_amount >= amount:
            # amount updation in users table
            users_table[user_name][2] -= amount
            users_table[receiver_account][2] += amount
            lg.info(f" {amount} transfer successfully and current balance is{users_table[user_name]} ")
            print(f" {amount} transfer successfully and current balance is{users_table[user_name]} ")
        else:
            lg.warning("Insufficient amount")
            print("Insufficient amount")
    else:
        lg.warning(f"{receiver_account} not found")
        print(f"{receiver_account} not found")