#Imports
from List import find_longer_list
from List import find_shorter_list
from List import find_common_elements
#Functions
#Name: multiply
#Inputs: Three numbers
#Purpose: Multiplies the three numbers
#Return: The product
def multiply(digit1, digit2, digit3):
    number = digit1 * digit2 * digit3
    return number
#Name: the_digits
#Inputs: A Three Digit Number
# Purpose Find The Digits Of A Three Digit Number
#Return the digits
def the_digits(number):
    digit1 = number // 100
    digit2 = (number % 100) // 10
    digit3 = (number % 10) // 1
    if digit1>0 and digit2==0 and digit3>0:
        return digit1, digit2, digit3
    elif digit1==0 and digit2 > 0 and digit3 > 0:
        return 1, digit2, digit3
    elif digit1 == 0 and digit2 == 0 and digit3 > 0:
        return 1, 1, digit3
    else:
        return digit1, digit2, digit3
#Name multiplicative_persistance
#Inputs: Three digits
#Purpose Finds persistence
#Returns the persistence
def  multiplicative_persistence(digit1, digit2, digit3):
    number = multiply(digit1, digit2, digit3)
    persistence=1
    while number >= 10:
        digit1, digit2, digit3 = the_digits(number)
        number = multiply(digit1, digit2, digit3)
        persistence += 1
    return persistence
#Name: lpsp
#Inputs three three digit number
# Purpose: Find largest persistance smallest number
# Return: number that fits qualities
def lpsp(number1, number2, number3):
    digit1_1, digit1_2, digit1_3 = the_digits(number1)
    digit2_1, digit2_2, digit2_3 = the_digits(number2)
    digit3_1, digit3_2, digit3_3 = the_digits(number3)
    numberp1 = multiplicative_persistence(digit1_1, digit1_2, digit1_3)
    numberp2 = multiplicative_persistence(digit2_1, digit2_2, digit2_3)
    numberp3 = multiplicative_persistence(digit3_1, digit3_2, digit3_3)
    if numberp1 > numberp2 and numberp1 > numberp3:
        return number1
    elif numberp2 > numberp1 and numberp2 > numberp3:
        return number2
    elif numberp3 > numberp1 and numberp3 > numberp2:
        return number3
    elif numberp1 == numberp2 and numberp1 == numberp3:
        if number1 < number2 and number1 < number3:
            return number1
        elif number2 < number1 and number2 < number3:
            return number1
        elif number3 < number1 and number3 < number2:
            return number3
        elif number1 == number2 and number1 < number3:
            return number1
        elif number2 == number3 and number2< number1:
            return number2
        elif number3 == number1 and number3<number2:
            return number1
        else:
            return number1
    elif numberp1 == numberp2 and numberp1 < numberp3:
        if number1 < number2:
            return number1
        elif number2 < number1:
            return number2
        else:
            return number1
    elif numberp1 == numberp3 and numberp1 < numberp2:
        if number1 < number3:
            return number1
        elif number3 < number1:
            return number3
        else:
            return number1
    elif numberp2 == numberp3 and numberp2 < numberp1:
        if numberp2 < numberp3:
            return number
        elif numberp3 < numberp2:
            return number3
        else:
            return number2
#Main
digit1, digit2, digit3 = input("Please give me 3 digits seperated by commas ").split(",")
digit1 = int(digit1)
digit2 = int(digit2)
digit3 = int(digit3)
print(multiplicative_persistence(digit1, digit2, digit3))


number1,number2,number3 = input("Please give three three digit numbers seperated by commas ").split(",")
number1 = int(number1)
number2 = int(number2)
number3 = int(number3)
print(find_longer_list( ['a','b','c','d', 1, 2, 3] , [2, 4, 'b', 'd', 'f' ] ))
print(find_shorter_list( ['a','b','c','d', 1, 2, 3] , [2, 4, 'b', 'd', 'f' ] ))
print(find_common_elements( ['a','b','c','d', 1, 2, 3] , [2, 4, 'b', 'd', 'f' ] ))
print(lpsp(number1, number2, number3))

        

