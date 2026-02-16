from pyscript import display, document 

def account_creation(e):
    document.getElementById("output").innerHTML = "" 

    username = document.getElementById("username").value
    username_length = len(username)

    password = document.getElementById("password").value
    password_length = len(password)

    # checking username and password length
    if username_length < 7:
        display(f"Username too short. Add at least {7 - username_length} more characters to proceed.", target="output")

    elif password_length < 10:
        display(f"Password too short. Add at least {10 - password_length} more characters to proceed.", target="output")
    
    # checking if there are letters
    elif password.isdigit():
        display(f'Password must include at least one letter', target = "output")

    # checking if there are digits
    elif password.isalpha():
        display(f'Password must include at least one digit', target = "output")

    # default block to be executed when all conditions are not met
    else:
        display("Account Created!", target="output")