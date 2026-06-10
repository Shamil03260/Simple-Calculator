import math
import random
import statistics


try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
except ValueError:
    print("Please enter a number")

history = []

def median():
    try:
        third_number = float(input("Enter the third number: "))
    except ValueError:
        print("Please enter a number")
    nums = [first_number, second_number, third_number]
    nums.sort()
    median_nums = statistics.median(nums)
    print("Median: ", median_nums)
    history.append(f"Median of {first_number}, {second_number}, {third_number} = {median_nums}")
def mode():
    try:
        third_number = float(input("Enter the third number: "))
    except ValueError:
        print("Please enter a number")
    nums = [first_number, second_number, third_number]
    nums.sort()
    mode_nums = statistics.mode(nums)
    print("Mode: ", mode_nums)
    history.append(f"Mode of {first_number}, {second_number}, {third_number} = {mode_nums}")
def rand(first_number, second_number):
    if first_number == second_number:
        print("Error")
    elif first_number < second_number:
        r = random.randint(int(first_number), int(second_number))
        print("Random: ", r)
        history.append(f"Random number betweeen {first_number} and {second_number} = {r}")
    elif first_number > second_number:
        r = random.randint(int(second_number), int(first_number))
        print("Random: ", r)
        history.append(f"Random number betweeen {first_number} and {second_number} = {r}")
def m():
    nums = [first_number, second_number]
    mean = statistics.mean(nums)
    print("Mean: ", mean)
    history.append(f"Mean of {first_number}, {second_number} = {mean}")
def s():
    nums = [first_number, second_number]
    sum_num = sum(nums)
    print("Sum: ", sum_num)
    history.append(f"{first_number} + {second_number} = {sum_num}")
def dif():
    difference = first_number - second_number
    print("Difference: ", difference)
    history.append(f"{first_number} - {second_number} = {difference}")
def sqr():
    try:
        number_for_sqrt = float(input("Enter the number for square root: "))
    except ValueError:
        print("Please enter a number")
    sqrt_num = math.sqrt(number_for_sqrt)
    print("Square Root: ", sqrt_num)
    history.append(f"√{number_for_sqrt} = {sqrt_num}")
def power():
    try:
        number_for_power = float(input("Enter the number for power: "))
        pow = int(input("Enter the power: "))
    except ValueError:
        print("Please enter a number")
    pew = math.pow(number_for_power, pow)
    print("Power: ", pew)
    history.append(f"{number_for_power}^{pow} = {pew}")
def multiply():
    mult = first_number * second_number
    print("Multiplision: ", mult)
    history.append(f"{first_number} * {second_number} = {mult}")
def divide():
    if second_number == 0:
        print("Error: Can't divide by zero")
        return
    else:
        div = first_number / second_number
        print("Division: ", div)
        history.append(f"{first_number} / {second_number} = {div}")
def division():
    if second_number == 0:
        print("Error: Can't divide by zero")
        return
    else:
        div_without_remainder = first_number // second_number
        print("Division without remainder: ", div_without_remainder)
        history.append(f"{first_number} // {second_number} = {div_without_remainder}")
def rem():
    if second_number == 0:
        print("Error: Can't divide by zero")
        return
    else:
        remainder = first_number % second_number
        print("Remainder: ", remainder)
        history.append(f"{first_number} % {second_number} = {remainder}")
def modul():
    choice = input("abs of sum or abs of difference(1/2): ")
    if choice == "1":
        sum = first_number + second_number
        if sum < 0:
            sum = abs(sum)
            print("abs of Sum: ", sum)
            history.append(f"|{sum}| = {sum}")
        else:
            print("abs of Sum: ", sum)
            history.append(f"|{sum}| = {sum}")
    elif choice == "2":
        diff = first_number - second_number
        if diff < 0:
            diff = abs(diff)
            print("abs of difference: ", diff)
            history.append(f"|{diff}| = {diff}")
        else:
            print("abs of difference: ", diff)
            history.append(f"|{diff}| = {diff}")


while True:
    print("1. Sum")
    print("2. Mean")
    print("3. difference")
    print("4. Square Root")
    print("5. Power")
    print("6. Multiply")
    print("7. Divide")
    print("8. Division without remainder")
    print("9. Remainder")
    print("10. Random")
    print("11. Absolute value")
    print("12. Mode")
    print("13. Median")
    print("14. Show history")
    print("0. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        s()
    elif choice == "2":
        m()
    elif choice == "3":
        dif()
    elif choice == "4":
        sqr()
    elif choice == "5":
        power()
    elif choice == "6":
        multiply()
    elif choice == "7":
        divide()
    elif choice == "8":
        division()
    elif choice == "9":
        rem()
    elif choice == "10":
        rand(first_number, second_number)
    elif choice == "11":
        modul()
    elif choice == "12":
        mode()
    elif choice == "13":
        median()
    elif choice == "14":
        if len(history) == 0:
            print("History is empty")
        else:
            for h in history:
                print(history)
    elif choice == "0":
        exit()
    else:
        print("Please enter a valid choice")