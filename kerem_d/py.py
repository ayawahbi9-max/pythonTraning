num_1 = input("Enter a number: ")
if num_1.count("-")>0:
    print ("negative number found")
    num_2 = num_1.replace("-", "")
    len= len(num_2)

if "." in num_1:
    index = num_1.index(".")
    num_2 = num_1[:index]
    len= len(num_2)

if "0" in num_1:
    index = num_1.index("0")
    num_2 = num_1[1:]
    len= len(num_2)

    print ("break point")

else:
    num_as_str = str(num_1)
    len = len(num_as_str)
print (len)