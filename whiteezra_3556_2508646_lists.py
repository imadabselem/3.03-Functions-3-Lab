


#Name: find_longer_list
#Purpose: compares 2 lists to find the longer one
#Input(s): list 1 and list 2
#Return(s): returns longer list first if equal

def find_longer_list(list1,list2):
    len1 = len(list1)
    len2 = len(list2)
    if len1 > len2:
        return list1
    elif len1 < len2:
        return list2
    else:
        return list1

#Name: find_shorter_list
#Purpose: compares 2 lists to find the shorter one
#Input(s): list 1 and list 2
#Return(s): returns shorter list first if equal

def find_shorter_list(list1,list2):
    len1 = len(list1)
    len2 = len(list2)
    if len1 > len2:
        return list2
    elif len1 < len2:
        return list1
    else:
        return list1

#Name: find_common_elements
#Purpose: takes two lists finds common elements
#Input(s): list1 and list2
#Return(s): list with the common elements

def find_common_elements(list1,list2):
    elements = []
    while len(list1) > 0:
        ind1 = list1.pop()
        if ind1 in list2:
            elements.append(ind1)
    return elements
        
