####Imports####
from lists import find_longer_list, find_shorter_list, find_common_elements


####Defining Variables####



####Defining Functions####
#Name: multiply_digits
#Purpose: Multiplies all digits of the number given
#Input: num
#Return: product
def multiply_digits(num):
    product=1
    while num>0:
        digit=num%10
        product=product*digit
        num=num//10
    return product

#Name: is_single_digit
#Purpose: Determines if the number given is a single digit
#Input: num
#Return: True or False
def is_single_digit(num):
    if num<10:
        return True
    else:
        return False

#Name: multiplicative_persistence(num)
#Purpose: Finds the multiplicative persistence of the given number
#Input: num
#Return: persistence
def multiplicative_persistence(num):
    persistence=0
    while is_single_digit(num)==False:
        num=multiply_digits(num)
        persistence=persistence+1
    return persistence

#Name: largest_multiplicative_persistence
#Purpose: Finds the smallest number with the largest persistence in a given range
#Input: start, end
#Return: max_persistence_number
def largest_multiplicative_persistence(start, end):
    current=start
    largest_persistence=-1
    max_persistence_number=start
    while current<=end:
        current_persistence=multiplicative_persistence(current)
        if current_persistence>largest_persistence:
            largest_persistence=current_persistence
            max_persistence_number=current
        elif current_persistence==largest_persistence and current<max_persistence_number:
            max_persistence_number=current
        current=current+1
    return max_persistence_number


####Main Program####
num=int(input("Give me a positive integer: "))
answer=multiplicative_persistence(num)
print("The multiplicative persistence is:", answer)
user_range=input("Give a range of numbers ('start,end'): ").split(",")
start_num=int(user_range[0])
end_num=int(user_range[1])
max_persistence_number=largest_multiplicative_persistence(start_num,end_num)
print("The number with the largest persistence is:", max_persistence_number)
print(find_longer_list(['a','b','c','d',1,2,3],[2,4,'b','d','f']))
print(find_shorter_list(['a','b','c',1,2,3],[2,4,'b','d','f']))
print(find_common_elements(['a','b','c',1,2,3],[2,4,'b','d','f']))

