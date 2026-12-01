dates = ["2023-01-01", "2023-01-02", "2023-12-03", "2023-01-25", "2023-02-03", "2023-01-22"]
def phy_calc(date):
        if "-01-" in date:
             print("1$")
             return 1
        else:
             print("0$")
             return 0
total_comission = 0
sum = 0
for date in dates:
  num =  phy_calc(dates)
  sum = sum + num
print("Total comission: ", sum)
total_comission = total_comission + sum


