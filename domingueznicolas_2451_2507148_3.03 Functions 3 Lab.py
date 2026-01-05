####################################IMPORTS##############################################
from lists import find_longer_list, find_shorter_list, find_common_elements
####################################VARIABLES##############################################
range1,range2 = input("Please give me 2 integers separated by a comma: ").split(",")
####################################FUNCTIONS##############################################

#Name: mult_persistence
#Purpose: finds the multiplicative persistence of the inputed number
#Inputs: num (Integer)
#Return: count (integer)
def mult_persistence(num):
    count = 0
    while num >= 10:
        product = 1
        storage_num = num
        while storage_num > 0:
            digit = storage_num % 10
            product *= digit
            storage_num //= 10
        num = product
        count += 1
    return count
#Name: largest_persistence
#Purpose: finds the smallest number with the largest persistence within a range of numbers.
#Inputs: minR and maxR (integer)
#Return: check or num_list (integer)
def largest_persistence(minR,maxR):
    check = minR + 1
    max_persistence = check
    while check < maxR-1:
        if mult_persistence(check) > mult_persistence(max_persistence):
            max_persistence = check
        check += 1
    return max_persistence
        
    
####################################MAIN CODE##############################################
if int(range1) > int(range2):
    maxR = int(range1)
    minR = int(range2)
else:
    maxR = int(range2)
    minR = int(range1)
print(largest_persistence(minR,maxR))

print(find_longer_list( ['a','b','c','d',1,2,3] , [2,4,'b','d','f'] ))
#this should print [‘a’,’b’,’c’,’d’,1,2,3]

print(find_shorter_list( ['a','b','c',1,2,3] , [2,4,'b','d','f'] ))
#this should print [2,4,’b’,’d’,’f’]

print(find_common_elements( ['a','b','c',1,2,3] , [2,4,'b','d','f'] ))
#this should print [‘b’,2] or [2,’b’]

