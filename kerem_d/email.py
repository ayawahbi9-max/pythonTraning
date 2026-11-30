
email = input("Enter your email: ")
if "@" in email and "." in email:
    print("Email is valid")
else:
    print("Email is fffinvalid")

index_1 = email.index("@")
index_2 = email.index(".")

if index_1 < index_2:
    print("Email is valid")
    else:
    print("Email is invalid")