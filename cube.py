num = int(input("Enter a number: "))
if num >= 0:
    print(format(pow(num, 1.0/3), ".2f"))
else: #MYRRO POGI
    print("-" + str(format(pow(-num, 1.0/3), ".2f")))
