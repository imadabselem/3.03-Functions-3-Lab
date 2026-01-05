
##imports##


from Lists import longlist, shortlist, findcommon


##function contracts##


##Name:digits(num)
##Purpose:turns a positive integer into a list of their digits
##Input(s): one integer
##Return(s): one list

##Name:multiplynums(nums)
##Purpose:multiply digits in a given list and return the product
##Input(s): one list
##Return(s): one integer

##Name:persist(num)
##Purpose:gives the multiplicative persistence of a positive number
##Input(s): one integer
##Return(s): one integer

##Name:largestpersist(one, two)
##Purpose: finds smallest number in range with largest multiplicative persistence
##Input(S): two integers
##Return(s): two integers

##function definition##


def digits(num):
    nums = []
    while num > 0:
        nums.append(num % 10)
        num //= 10
    return nums

def multiplynums(nums):
    result = 1
    x = 0
    while x < len(nums):
        result *= nums[x]
        x += 1
    return result

def persist(num):
    count = 0
    while num >= 10:
        digit = digits(num)
        num = multiplynums(digit)
        count += 1
    return count

def largestpersist(one, two):
    if one == two:
        return one, persist(one)
    nextnum, nextval = largestpersist(one + 1, two)
    current = persist(one)
    if current > nextval:
        return one, current
    elif current < nextval:
        return nextnum, nextval
    else:
        return min(one, nextnum), current


##main program##

    
##print("Please input a positive integer, and this code will determine and return its multiplicative persistence.")
##try:
##    num = int(input("Number: "))
##    if num > 0:
##        result = persist(num)
##        print(f"The multiplicative persistence of {num} is {result}.")
##    else:
##        print("Input a POSITIVE integer fool.")
##except ValueError:
##    print("Not this, input a positive integer instead.")
##
##print("Enter two numbers separated by a comma as the range.")
##
##try:
##    start, end = map(int, input("Range: ").split(","))
##    if start > 0 and end > 0 and start <= end:
##        number, pers = largestpersist(start, end)
##        print(f"The smallest number with the largest persistence of {pers} in the range {start}-{end} is {number}.")
##    else:
##        print("Invalid. Enter positive numbers with lowest first.")
##except ValueError:
##    print("Invalid. Enter two numbers separated by a comma.")

print(longlist( ['a','b','c','d',1,2,3] , [2,4,'b','d','f'] ))
#this should print [‘a’,’b’,’c’,’d’,1,2,3]

print(shortlist( ['a','b','c','d',1,2,3] , [2,4,'b','d','f'] ))
#this should print [2,4,’b’,’d’,’f’]

print(findcommon( ['a','b','c',1,2,3] , [2,4,'b','d','f'] ))
#this should print [‘b’,2] or [2,’b’]

