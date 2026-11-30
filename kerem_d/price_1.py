price_1 = "28$"
price_2 = "12$"
new_price_1 = price_1.replace("$"," ")
new_price_2 = price_2.replace("$"," ")
final_price_1 = int(new_price_1)
final_price_2 = int(new_price_2)
print(final_price_1 + final_price_2, "$")