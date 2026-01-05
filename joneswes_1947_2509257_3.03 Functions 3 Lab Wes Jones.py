###Multiplicative Persistence
##1.
#Name: multi_persistence
#Purpose: Take the digits of the number and multiply them together to get a new number.
#Take the digits of the new number, multiply them together and get another number.
#Continue this process until you get down to a single digit.
#The number of times you have to multiply a number’s digits to get
#down to a single digit is called the persistence of the number. 
#Input(s): number integer
#Return(s): The multipliateive persistence of a positive integer


def multi_persistence(number):
    count = 0           #<--- Tracks the times multiplied
    while number >= 10:     
        product = 1          #<---- product is 1 so it doesnt affect multiplication

        while number > 0:    #<---- this loop goes till there is no more digits
            product *= number % 10  #<--- This will get the last digit of the number
            number //= 10        #<---- Had to do some reasearch on how to seperate the digits including '% 10'

        number = product     #Set number as the result of the mutiplication    
        count += 1  #<--- 1 is added when one of the multiplications are completed

    return count  #<-- Counts the multiplicative persistence.

##2.
#Name: large_persistence_in_range
#Purpose:Finds the smallest number with the largest persistence within a range of numbers.
#Input(s):None
#Return(s): The smallest number with the largest persitencine in the range.
def large_persistence_in_range(first, end):
    current = first  #<-- keeps track
    biggest = -1
    answer = first

    while current <= end:
        pers = multi_persistence(current)

        if pers > biggest:
            biggest = pers
            answer = current

        current = current + 1

    return answer

#1. Instructions
print("This is a multiplicative persistence calculator")
number = int(input("Enter a positive number: "))

#1. Output
if number <= 0:
    print("Enter a positive number.")
else:
    print("Persistence:", multi_persistence(number))
#2. Instructions
print("This will find the smallest number with the largest persistence within your inputed range.")

print("Enter the beggining of the range(an integer):")
first = int(input())

print("Enter the end of the range(an integer):")
end = int(input())

result = large_persistence_in_range(first, end)

result_persistence = multi_persistence(result)
#2. Output
print("The number is", result , "with a persitence of", result_persistence)



    
