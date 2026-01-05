#Name:find_longer_list
#Purpose:find longer list
#Input(s):two lists
#Return(s):longer list
def find_longer_list(list1,list2):
    len1=len(list1)
    len2=len(list2)
    if len1<len2:
        return list2
    elif len1>len2:
        return list1
    else:
        return list1
#Name:find_shorter_list
#Purpose:find shorter list
#Input(s):two lists
#Return(s):shorter list
def find_shorter_list(list1,list2):
    len1=len(list1)
    len2=len(list2)
    if len1>len2:
        return list2
    elif len1<len2:
        return list1
    else:
        return list1
#Name:find_common_elements
#Purpose:find common elements
#Input(s):two lists
#Return(s):common elements list
def find_common_elements(list1,list2):
    commonList=[]
    index=0
    while index<len(list1):
        if list1[index] in list2:
            commonList.append(list1[index])
            index=index+1
        else:
            index=index+1
    return(commonList)    
