#Name: find_longer_list
#Purpose: Takes in two lists and returns the longer list. 
#Input(s): Two Lists
#Return(s): The longer list

def find_longer_list(list1, list2):
    if len(list1) >= len(list2):
        return list1
    else:
        return list2

#Name: find_shorter_list
#Purpose: Takes in two lists and returns the shorter list.
#Input(s): Two lists
#Return(s): The shorter list

def find_shorter_list(list1, list2 ):
    if len(list1) <= len(list2):
        return list1
    else:
        return list2

#Name: find_common_elements
#Purpose: Which takes in two lists and returns a list of common elements (their intersection)..
#Input(s): Two lists
#Return(s): The common elements

def find_common_elements(list1, list2):
    common_elements = []

    for item in list1:
        if item in list2 and item not in common_elements:  # <-- Since we learned 'in' statements I assume we can use 'not in'.
            common_elements.append(item)

    return common_elements
    
 




print(find_longer_list( ['a','b','c','d',1,2,3] , [2,4,'b','d','f'] ))


print(find_shorter_list( ['a','b','c',1,2,3] , [2,4,'b','d','f'] ))


print(find_common_elements( ['a','b','c',1,2,3] , [2,4,'b','d','f'] ))
