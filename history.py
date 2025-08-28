import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s-] - %(message)s"
)
#users_table
users_table = {12345:["Bindu","himabindhuvaddevolu@gmail.com", 10000]
               ,123456:["hima","bindhuvaddedvolu@gmail.com",3000]}
# history function
def history(user_name):
    lg.info("user in history page")
    print("History function under development process...")
    pass
# exit function
def exit_fun():
    lg.info("user in  exit page")
    print("Successfully exited, thankyou for using codegnan online banking")
    return True
    pass