def password_validated(password):
    if len(password) >= 8 and any(c.isdigit() for c in password) and any(c.isupper() for c in password):
        return True
    else:
        return False 
    
password = input("Give password to validate: ")
if password_validated(password):
    print("Password is valid.")
else:
    print("Password is invalid: Use at least 8 characters, numbers, and uppercase.")
