#Functions
#Name: find_longer_list
#Purpose: Finds the longer of two lists
#Inputs: two lists
#Returns the longer list or the first list
def find_longer_list(list1, list2):
    if len(list1)> len(list2):
        return list1
    elif len(list2)>len(list1):
        return list2
    else:
        return list1
#Name find_shorter_list
#Purpose Finds the shorter of two lits
#Inputs: two lits
#Returns the longer list or the first list
def find_shorter_list(list1, list2):
    if len(list1) < len(list2):
        return list1
    elif len(list2) < len(list1):
        return list2
    else:
        return list1
#Name: find_common_elements
#Purpose finds common elements in both lists
#Inputs two lists
#Returns the a list with the common elements of both lists
def find_common_elements(list1,list2):
    finallist = [ ]
    oglist = find_longer_list(list1, list2)
    listlen = len(oglist)
    i = 0
    while i <= (listlen-1):
        x = oglist[i]
        i += 1
        if x in list1 and x in list2:
            finallist.append(x)
    return finallist
            
