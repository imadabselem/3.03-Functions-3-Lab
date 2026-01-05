####################################IMPORTS##############################################

####################################VARIABLES##############################################

####################################FUNCTIONS##############################################

#Name: find_longer_list
#Purpose: takes in two lists and returns the longer list. If the lists are the same length, it returns the first supplied list.
#Inputs: list1, list2 (lists)
#Return: list1 or list2 (list)
def find_longer_list(list1,list2):
    if len(list1) > len(list2):
        return list1
    elif len(list1) < len(list2):
        return list2
    else:
        return list1

#Name: find_shorter_list
#Purpose: takes in two lists and returns the shorter list. If the lists are the same length, it returns the first supplied list.
#Inputs: list1, list2 (lists)
#Return: list1 or list2 (list)
def find_shorter_list(list1,list2):
    if len(list1) > len(list2):
        return list2
    elif len(list1) < len(list2):
        return list1
    else:
        return list1

#Name: find_common_elements
#Purpose: takes in two lists and returns a list of common elements (their intersection).
#Inputs: list1 and list2 (lists)
#Return: commonList
def find_common_elements(list1,list2):
    commonList = []
    check = 0
    counter = 0
    while len(list1) > check:
        while len(list2) > counter:
            if list1[check] == list2[counter]:
                commonList.append(list1[check])
            counter += 1
        counter = 0
        check += 1
    return commonList
####################################MAIN CODE##############################################
