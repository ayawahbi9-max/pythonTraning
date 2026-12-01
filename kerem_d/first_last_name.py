def cheak_name(name_1, name_2):
    last_name_1 = name_1.split()[-1]
    last_name_2 = name_2.split()[-1]
    if last_name_1 == last_name_2:
        print("same last name")
    else:
        print("different last name")

name_1 = "Noa Halabi"
name_2 = "Danial Halabi"
cheak_name(name_1, name_2)
