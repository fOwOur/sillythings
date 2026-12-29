import sys

sys.set_int_max_str_digits(10000000)

a = 0
b = 0
O = "0"
N = "0"

a2 = 0
b2 = 0
O2 = "0"

c = 0
d = 0

print("- - - [Bird's Array Notation Calculator <(O )] - - -")
print("- - -")
print("")
ask = input("Before we begin, would you like a simple explanation of how Bird's Array Notation works? (Y/N): ")

if ask == "Y":
    print("- - -")
    print("Bird's Array Notation (BAN) is a googological system created by Chris Bird used to make extremely large numbers. \nIt is based off of Bowers' Exploding Array Function (BEAF).")
    print("The array goes as follows: (a, b, #). \nA and B are both values, while # evaluates to Knuth's arrow notation.")
    print("")
    print("Example: (3, 3, 2)")
    print("(3, 3, 2) evaluates to 3↑↑3, or 3^3^3, which equals 7625597484987.")
    print("")
    print("Not only that, # can also be another array. These are called nested arrays.")
    print("")
    print("Example: (4, 2 (5, 5, 2))")
    print("This is equal to 4^((5, 5, 2) arrows in between)^2.")
    print("")
    print("Disclaimer: because of how fast this notation grows, this calculator will be limited to 4 hyperoperations. \nIt can be incredibly easy to cause an overflow error!!")
    print("- - -")
    print("RULES:")
    print("")
    print("Rule 1: (a) = a, and (a, b) = a**b. \nRule 2: drop any 1 at the end of the array; (#, 1) -> (#), where # stands for the rest of the array.")
    print("Rule 3: If 1 is the second entry, value collapses to the first entry. (a, 1, #) ->")
    print("Rule 4: If 1 is the third entry, the array expands to b copies of a, leading into a nested copy with b decreased by 1.")
    print("Rule 5: If the third entry is greater than 1, nest the array into its second slot while lowering the third entry by 1. \n(a, b, c #) -> (a (a, b - 1, c #), c - 1 #)")
    print("- - -")

e = input("How many entries? (3/4): ")

if e == "3":

    a = int(input("Input a value for a: "))
    b = int(input("Input a value for b: "))
    O = (input("Input a number (0-4) for O \nTo make a nested array, type N: "))

    def birdarray():
            
        if O == "0":
            return (a*b)
        if O == "1":
            return (a**b)
        if O == "2":
            return (a**b**b)
        if O == "3":
            return (a**b**b**b)
        if O == "4":
            return (a**b**b**b**b)

    result = birdarray()


    if O != "N":

        if (b == 0 and O == "0") or (b == 1):
            print("")
            print(f"Your array is {a}, which is equal to...")
            print("")
            print(a)
            print("")

        elif O == "1":
            print("")
            print(f"Your array is {a, b}, which is equal to...")
            print("")
            print(result)
            print("")
        else:
            print("")
            print(f"Your array is {a, b, O}, which is equal to...")
            print("")
            print(result)
            print("")

    elif O == "N" or "n":
        a2 = int(input("Input a value for a2: "))
        b2 = int(input("Input a value for b2: "))
        O2 = input("Input a value for O2 (0-4): ")

    def nestedbirdarray():
            if O2 == "0":
                return (a2*b2)
            if O2 == "1":
                return (a2**b2)
            if O2 == "2":
                return (a2**b2**b2)
            if O2 == "3":
                return (a2**b2**b2**b2)
            if O2 == "4":
                return (a2**b2**b2**b2**b2)

    result2a = nestedbirdarray()

    if O2 == "1":
            print("")
            print(f"Your array is {a, b, (a2, b2)}, which is equal to...")
            print("")
            print(f"{a}↑...({result2a} arrows in between)...↑{b}")
            print("")
    else:  
        print(f"Your array is {a, b, (a2, b2, O2)}, which is equal to...")
        print("")
        print(f"{a}↑...({result2a} arrows in between)...↑{b}")
        print("")


if e == "4":
    a = int(input("Input a value for a: "))
    b = int(input("Input a value for b: "))
    c = int(input("Input a value for c: "))
    d = int(input("Input a value for d: "))

    def birdarray():
                
        if c == "0":
                return (a*b)
        if c == "1":
                return (a**b)
        if c == "2":
                return (a**b**b)
        if c == "3":
                return (a**b**b**b)
        if c == "4":
                return (a**b**b**b**b)
    
    result = birdarray()

    if b == 1:
       print("")
       print(f"Your array is {a, b, c, d}.")
       print("")
       print(f"Cleaned up, your array is... \n{a}")
       print("or")
       print(a)
       print("") 

    if c > 1:
        print("")
        print(f"Your array is {a, b, c, d}.")
        print("")
        print(f"Cleaned up, your array is.. \n{a, b, {a, (b - 1), c, d}, (c - 1), d}")
        print("")

    if d == 1:
        print("")
        print(f"Your array is {a, b, c}, which is equal to...")
        print("")
        print(result)
        print("")


    print("this is the end of the calculator, tweet tweet <(O )")

    print ("")