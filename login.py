def login():
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username == "admin" and password == "1234":
        print("Access granted.")
    else:
        print("Access denied.")

login()