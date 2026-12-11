def check_even_odd(number):

    if number % 2 == 0:
        print(number, "is an Even Number")
    else:
        print(number, "is an Odd Number")


num = int(input("Enter a number: "))

check_even_odd(num)