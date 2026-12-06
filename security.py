def loadpassword():
    try:
        with open ('passwords.txt', 'r') as file:
            password = file.read().strip()
            return password if password else None
    except FileNotFoundError:
        return None
def createpassword():
    while True:
        print("Would you like to create a password?"
              "(1)Yes"
              "(2)No")
        answer = input()
        if answer == "1":
            password = input("enter a password")
            with open ('passwords.txt', 'w') as file:
                file.write(password)
            return password
        if answer == "2":
            print("No changes will be made")
        else:
            print("please enter a valid input")
def login(password):
    attempts = 0
    while attempts < 3:
        userAttempt = input("Enter your password: ")
        if userAttempt == password:
            print("Login Successful")
            return True
        elif userAttempt != password:
            print("Incorrect password")
            attempts += 1
    if attempts <= 3:
        print("Too many attempts | User Lock-Out")


def main():
    password = loadpassword()
    if password is None:
        password = createpassword()
        if password is None:
            return
    else:
        print("Password already exists")
    login(password)
main()
