##################Functions########################

#Name: find_longer_list
#purpose: takes in two lists and returns the longer list
#inputs: list1, list2 (lists)
#returns: long_list (list)

def find_longer_list(list1, list2):
    x=len(list1)
    y=len(list2)
    if x>=y:
        return list1
    else:
        return list2

#Name: find_shorter_list
#purpose: takes in two lists and returns the shorter list
#inputs: list1, list2 (lists)
#returns: short_list (list)

def find_shorter_list(list1, list2):
    x=len(list1)
    y=len(list2)
    if x<=y:
        return list1
    else:
        return list2

#name: find_common_elements
#purpose: takes two lists and returns their common elements
#inputs: list1, list2 (lists)
#returns: commonlist (list)

def find_common_elements(list1, list2):
    commonlist=[]
    for common in list1:
        if common in list2:
            if common not in commonlist:
                commonlist.append(common)
    return commonlist
