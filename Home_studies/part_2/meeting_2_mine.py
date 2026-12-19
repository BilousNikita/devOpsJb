email = input("Email: ")

if email.count("@") == 1:
    at_pos = email.index("@")
    domain = email[at_pos + 1:]
    if "." in domain:
        print("legal mail")
    else:
        print("not legal mail")
else:
    print("not legal mail")