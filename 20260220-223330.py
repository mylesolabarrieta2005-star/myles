username1 = "MylesKendrick"
password1 = "2005"

username2 = "myles"
password2 = "0417"

username3 = "kendrick"
password3 = "2007"

username4 = "sol"
password4 = "0710"

username5 = "yseult"
password5 = "1210"

attempts = 3

while attempts > 0:
    username = input("Username: ")
    password = input("Password: ")

    if (
        (username == username1 and password == password1) or
        (username == username2 and password == password2) or
        (username == username3 and password == password3) or
        (username == username4 and password == password4) or
        (username == username5 and password == password5)
    ):
        print("Successfully Logged In!")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print("Invalid username or password.")
            print(attempts, "attempt(s) remaining.\n")
        else:
            print("Too many failed attempts. Program will exit.")