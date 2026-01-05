#Name:mult_persist
#Purpose:find multiplicative persistence of number
#Input(s):integer
#Return(s): persistance
def mult_persist(num):
    count=0
    printNum=num
    product=1
    listNum=list(str(num))
    while len(listNum)>1:
        product=1
        index=len(listNum)-1
        while index>=0:
            product=int(listNum[index])*product
            index=index-1
        count=count+1
        listNum=list(str(product))
    return(f"The persistance of {printNum} is {count}")
#Name:small_persist
#Purpose:find number with smallest persistance
#Input(s):none
#Return(s): number
def small_persist():
    persList=[]
    numList=[]
    num1,num2= input("Please give me the min and max of your range separated by commas: ").split(",")
    numMin=int(num1)
    numMax=int(num2)
    while numMin<=numMax:
        string=list(mult_persist(numMin))
        count=int(string[-1])
        persList.append(count)
        numList.append(numMin)
        numMin=numMin+1
    index=0
    numCount=0
    maxPers=persList[0]
    while index<len(persList):
        if persList[index]>maxPers:
            maxPers=persList[index]
            numCount=index
            index=index+1
        else:
            index=index+1
    return (f"The smallest number in range from {num1}-{num2} is {numList[numCount]} with a persistance of {maxPers}")   
####################################################################################################################
from lists import find_shorter_list 
from lists import find_longer_list
from lists import find_common_elements
    










