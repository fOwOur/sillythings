import sys

sys.set_int_max_str_digits(0)

result = 0

# other things ^^^

print("")
print("[Fast-Growing Hierarchy Calculator]")
print("")

print("- - -")
print("The fast-growing hierarchy is a certain hierchy mapping ordinals to functions f_a. \nFor large ordinals a, f_a may grow very rapidly. \nIt is also a popular benchmark for large number functions.")
print("- - -")

print("")

def tetrate_two(n):
        if n == 0:
            return 1
        result = 2
        for _ in range(n - 1):
            result = 2 ** result

        return result

def tetrate_n(n):
        if n == 0:
            return 1
        result = n
        for _ in range(n - 1):
            result = n ** result

        return result

a = input("Input an ordinal for 'a' (w, type anything else to not use): ")
m = int(input("Input a value for 'm': "))
n = int(input("Input a value for 'n': "))

if a != "w" and m == 0:
    
    result = n + 1

    print(f"Formula: f_{m}({n})")
    print("Result:")
    print("")
    print(result)

if a != "w" and m > 0:

    if m == 1:

        result = 2*n

        print(f"Formula: f_{m}({n})")
        print("Result:")
        print("")
        print(result)

    if m == 2:

        result = 2 ** n

        print(f"Formula: f_{m}({n})")
        print("Result:")
        print("")
        print(result)

    if m == 3:

        if n > 5:
            print(f"Formula: f_{m}({n})")
            print("n >=6 will most likely cause your computer to freeze.")

        else:

            result = tetrate_two(n)

            print(f"Formula: f_{m}({n})")
            print("Result:")
            print("")
            print(result)

    if m == 4:
          print(f"Formula: f_{m}({n})")
          print("m >=4 will most likely cause your computer to freeze.")

if a == "w" and m == 0:

    if n > 3:
         print(f"Formula: f_ω({n})")
         print("n >= 4 will most likely cause your computer to freeze.")

    else:

         result = tetrate_n(n)
         
         print(f"Formula: f_ω({n})")
         print("Result:")
         print("")
         print(result)

if a == "w" and m > 1:

     o = input("Add, exponentiate, or multiply m to a? (A/M/E) \nResult will be formatted using Bird's Array Notation/BEAF.  ")

     if o == "A":

          print(f"Formula: f_ω+{m}({n})")
          print("Array: ")
          print("")
          print(f"{n, n, m, 2}")

     if o == "M":
          
          print(f"Formula: f_ω*{m}({n})")
          print("Array: ")
          print("")
          print(f"{n, n, n, m}")

     if o == "E":
          
          print(f"Formula: f_ω**{m}({n})")
          print("Array: ")
          print("")
          print(f"{n} & {m} = ({m} ...({n} arrays)... {m})")

print("")
print(r"This is the end of the calculator \(^o^)/")
print("")