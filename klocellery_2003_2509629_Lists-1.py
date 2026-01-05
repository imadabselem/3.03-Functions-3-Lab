############Imports############################

#########  Define Variables #######################

#########  Define Functions #######################

#Name: find_longer_list
#Purpose: takes in two lists and returns the longer list
#Input(s): 2 lists
#Return(s): the longer list
def find_longer_list(list_1, list_2):
    length_1=len(list_1)
    length_2=len(list_2)
    int(length_1)
    int(length_2)
    if length_1 > length_2:
        return list_1
    elif length_1 < length_2:
        return list_2
    else:
        return list_1

#Name: find_shorter_list
#Purpose: takes in two lists and returns the shorter list
#Input(s): 2 lists
#Return(s): the shorter list
def find_shorter_list(list_1, list_2):
    length_1=len(list_1)
    length_2=len(list_2)
    int(length_1)
    int(length_2)
    if length_1 > length_2:
        return list_2
    elif length_1 < length_2:
        return list_1
    else:
        return list_1

#Name: find_common_elements
#Purpose: takes in two lists and returns the common elements
#Input(s): 2 lists
#Return(s): the common elements of both lists
def find_common_elements(list1, list2):
    common_elements = []
    list_num1 = 0

    while list_num1 < len(list1):
        list_num2 = 0
        while list_num2 < len(list2):
            if list1[list_num1] == list2[list_num2] and list1[list_num1] not in common_elements:
                common_elements.append(list1[list_num1])
            list_num2 += 1
        list_num1 += 1

    return common_elements

############MAIN PROGRAM ######################

result = find_longer_list([1, 4], [1, 2])
print(result)

result = find_shorter_list([1, 4], [1, 2])
print(result)

print(find_longer_list( ["a","b","c","d",1,2,3] , [2,4,"b","d","f"] ))

print(find_shorter_list( ["a","b","c",1,2,3] , [2,4,"b","d","f"] ))

print(find_common_elements( ["a","b","c",1,2,3] , [2,4,"b","d","f"] ))