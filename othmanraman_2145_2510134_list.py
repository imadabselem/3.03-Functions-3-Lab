# Name: find_longer_list
# Purpose: returns the longer of two lists
# Inputs: list1 (list), list2 (list)
# Returns: the longer list; if equal length, returns list1
def find_longer_list(list1, list2):
    if len(list1) >= len(list2):
        return list1
    return list2

# Name: find_shorter_list
# Purpose: returns the shorter of two lists
# Inputs: list1 (list), list2 (list)
# Returns: the shorter list; if equal length, returns list1
def find_shorter_list(list1, list2):
    if len(list1) <= len(list2):
        return list1
    return list2

# Name: find_common_elements
# Purpose: returns common elements between two lists
# Inputs: list1 (list), list2 (list)
# Returns: list of shared elements
def find_common_elements(list1, list2):
    common=[]
    i=0
    while i < len(list1):
        if list1[i] in list2 and list1[i] not in common:
            common.append(list1[i])
        i+=1
    return common
