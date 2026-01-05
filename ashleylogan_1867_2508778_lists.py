#lists

#######################Functions###########################

#Name: find_longer_list
#Purpose: takes in two lists and returns the longer list. If the lists are the same length, it returns the first supplied list
#Inputs: list1, list2
#Outputs: Which ever list is longer, or, if they're the same, which ever one was first

def find_longer_list(list1,list2):
    if len(list1) > len(list2):
        return list1
    elif len(list2) > len(list1):
        return list2
    else:
        return list1

#Name: find_shorter_list
#Purpose: takes in two lists and returns the shorter list. If the lists are the same length, it returns the first supplied list
#Inputs: list1, list2
#Outputs: Which ever list is shorter, or, if they're the same, which ever one was first

def find_shorter_list(list1, list2):
    if len(list1) < len(list2):
        return list1
    elif len(list2) < len(list1):
        return list2
    else:
        return list1


#Name: find_common_elements
#Purpose:takes in two lists and returns a list of common elements (their intersection).
#Inputs: Two lists
#Outputs: The common elements between the lists(list)

def find_common_elements(list1, list2):
    common_elements = []
    counter1 = 0
    len1 = len(list1)
    len2 = len(list2)
    while counter1 < len1:
        current_item1 = list1[counter1]
        found_elements_for_item1 = False
        counter2 = 0
        while counter2 < len2:
            current_item2 = list2[counter2]
            if current_item1 == current_item2:
                found_elements_for_item1 = True
            counter2 += 1
        if found_elements_for_item1 and current_item1 not in common_elements:
            common_elements.append(current_item1)
        counter1 += 1 
    return common_elements

lista = ['a','b','c',1,2,3]
listb = [2,4,'b','d','f']
answer = find_common_elements(lista,listb)
print(f"The common elements in your 2 lists are {answer}.")
print(find_longer_list( ['a','b','c','d',1,2,3] , [2,4,'b','d','f']))
print(find_shorter_list(['a','b','c','d',1,2,3] , [2,4,'b','d','f']))



