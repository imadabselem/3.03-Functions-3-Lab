from lists import find_longer_list,find_shorter_list,find_common_elements

#Name: seperate_digits
#Purpose: seperates the digits in a number
#Input(s): num (int)
#Returns(s): list of the digits

def seperate_digits(num):
    num = str(num)
    numlist = list(num)
    return numlist

#Name: multiply_list
#Purpose: multiplies numbers in a list together
#Input(s): list of numbers
#Returns(s): multiplied number

def multiply_list(numlist):
    num = 1
    while len(numlist) > 0:
        integer = numlist.pop()
        integer = int(integer)
        num = num*integer
    return num

#Name: find_persistence
#Purpose: finds the multiplicative persistence of a number
#Input(s): a number
#Returns(s): persistence

def find_persistence(num):
    persistence = 0
    digits = seperate_digits(num)
    while len(digits) > 1:
        num = multiply_list(digits)
        digits = seperate_digits(num)
        persistence += 1
    return persistence

#Name: get_numbers
#Purpose: finds all numbers within set range
#Input(s): two numbers
#Returns(s): list of numbers

def get_numbers(numlow,numhigh):
    num = int(numlow)
    numlist = []
    while int(numlow) <= num and num <= int(numhigh):
        numlist.append(num)
        num += 1
    return numlist



#Name: find_smallest_persistence
#Purpose: finds the smallest number within a set range
#Input(s): two numbers seperated by ,
#Returns(s): number

def find_smallest_persistence(numlow,numhigh):
    numlist = get_numbers(numlow,numhigh)
    bestnum = numlist.pop()
    while len(numlist) > 0:
        num = numlist.pop()
        per1 = find_persistence(num)
        perbest = find_persistence(bestnum)
        if per1 > perbest:
            bestnum = num
        elif per1 == perbest and num < bestnum:
            bestnum = num
    return bestnum



### - Main Program - ###

num = int(input("give an integer you want the multiplicative persistence of"))
persistence = find_persistence(num)
print(persistence)

numlow,numhigh = input("input a range that you want the highest multiplicative persistence within a set range first provide the low end of the range then the high end seperated by commas ex.  1,5").split(',')
numlow,numhigh = int(numlow),int(numhigh)
result = find_smallest_persistence(numlow,numhigh)
print(result)

print(find_longer_list( ['a','b','c','d',1,2,3] , [2,4,'b','d','f'] ))
#this should print ['a’,’b’,’c’,’d’,1,2,3]
print(find_shorter_list( ['a','b','c',1,2,3] , [2,4,'b','d','f'] ))
#this should print [2,4,’b’,’d’,’f’]
print(find_common_elements( ['a','b','c',1,2,3] , [2,4,'b','d','f'] ))
#this should print ['b’,2] or [2,’b’]






