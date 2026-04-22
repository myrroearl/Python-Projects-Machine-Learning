from milleza import Fraction

def get_fraction_input():

    numerator = int(input("Enter Numerator: "))
    denominator = int(input("Enter Denominator: "))
    return Fraction(numerator, denominator)
    

print("Fraction 1:")
fraction1 = get_fraction_input()

print()
print("Fraction 2:")
fraction2 = get_fraction_input()

print()
print("Fraction 1: ", fraction1)
print("Fraction 2: ", fraction2)

print()
sum_fraction = fraction1 + fraction2
print("Sum: ", sum_fraction)

product_fraction = fraction1 * fraction2
print("Product: ", product_fraction)