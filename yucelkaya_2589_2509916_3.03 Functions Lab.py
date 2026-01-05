##################Functions###################

##Multiplicative Persistance

#name: mult_pers
#purpose: finds multiplicative persistance of a number
#inputs: n (str)
#returns: counter (peristance)
def mult_pers(n):
    n=str(n)
    counter=0
    while len(str(n))-1>0:
        x=len(n)-1
        n=list(n)
        while x>0:
            n[x-1]=int(n[x-1])*int(n[x])
            x-=1
        n=str(n[0])
        counter+=1
    return counter

#name: smallnum_largpers
#purpose: find the smallest number with the highest persistance in a set range
#inputs: start, end (ints)
#returns: small_num, pers (ints)

def smallnum_largpers(start, end):
    small_num=start
    pers=0
    while start<=end:
        p=mult_pers(start)
        if p>pers:
            pers=p
            small_num=start
        start+=1
    return small_num, pers
#####################imports###############################
from Lists import find_longer_list
from Lists import find_shorter_list
from Lists import find_common_elements
################Main program##############################

num=int(input("Please input a positive integer and find out it's multiplicative persistence!"))
while num<=0:
    num=int(input("Invalid input, try again"))
else:
    print(f"The multiplicitave persistance of {num} is {mult_pers(num)}!")

start,end=int(input("Give me a starting number")), int(input("Give me an end number"))
small_num, pers=smallnum_largpers(start,end)
print(f"The largest persistance is {pers} and the smallest number with that persistance is {small_num}")

###########################testing##########################
print(find_longer_list(['a', 'b', 'c', 'd', 1, 2, 3], [2, 4, 'b', 'd', 'f']))
print(find_shorter_list(['a', 'b', 'c', 'd', 1, 2, 3], [2, 4, 'b', 'd', 'f']))
print(find_common_elements(['a', 'b', 'c', 'd', 1, 2, 3], [2, 4, 'b', 'd', 'f']))
