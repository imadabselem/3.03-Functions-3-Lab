#Name: find_longer_list()
#Purpose: Returns which list is longer. If the lists are equal in length, it returns the first list
#Input: list1, list2
#Return: longer_list
def find_longer_list(list1, list2):
    if len(list1)>=len(list2):
        return list1
    else:
        return list2

#Name: find_shorter_list
#Purpose: Returns which list is shorter. If the lists are equal in length, it returns the first list
#Input: list1, list2
#Return: shorter_list
def find_shorter_list(list1, list2):
    if len(list1)<=len(list2):
        return list1
    else:
        return list2
    
#Name: find_common_elements
#Purpose: Finds the common elements between two lists and returns them as a list
#Input: list1, list2
#Return: common_element_list
def find_common_elements(list1, list2):
    common_element_list=[]
    element1=0
    while element1<len(list1):
        element=list1[element1]
        element2=0
        while element2<len(list2):
            if element==list2[element2]:
                if element not in common_element_list:
                    common_element_list.append(element)
            element2+=1
        element1+=1
    return common_element_list

            
