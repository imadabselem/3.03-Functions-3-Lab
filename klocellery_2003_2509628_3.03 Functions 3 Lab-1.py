############ Imports ############################

############ Define Variables ###################

############ Define Functions ###################

#Name: mulit_persistence
#Purpose: Takes a number with more than one digit and get it down to a single digit
#Input(s): a positive integer
#Return(s): the multiplicative persistence
def mulit_persistence(number):
    count = 0
    while number >= 10:
        product = 1
        while number > 0:
            product *= number % 10
            number //= 10
        number = product
        count += 1
    return count

#Name: smallest_with_largest_persistence
#Purpose: Finds the smallest number with the largest persistence in a given range
#Input(s): Two integers
#Return(s): The number with the largest persistence
def smallest_with_largest_persistence(first, last):
    max_persistence = -1
    smallest_number = first
    current_number = first
    while current_number <= last:
        current = mulit_persistence(current_number)
        if current > max_persistence:
            max_persistence = current
            smallest_number = current_number
        current_number += 1
    return smallest_number

############ MAIN PROGRAM ######################

number = int(input("Enter a positive integer to find its multiplicative persistence: "))
print("The multiplicative persistence is:", mulit_persistence(number))

first = int(input("Enter the first number of the range: "))
last = int(input("Enter the second number of the range: "))
print("The smallest number with the largest persistence in the range is:",smallest_with_largest_persistence(first, last))