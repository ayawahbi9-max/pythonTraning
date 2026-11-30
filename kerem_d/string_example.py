firstname = input('Enter your first name: ')
lastname = input('Enter your last name: ')
first_len=len(firstname)
last_len=len(lastname)
if first_len>last_len:
    print(f"first name is {firstname} is more longer than last name {lastname}")
else:
    print(f"last name is {lastname} is longer than first name {firstname}")
