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
# Multiplacative Persistance

# Name: digit_product
# Purpose: multiplies the digits of a positive integer
# Inputs: num (int)
# Returns: product of digits (int)
def digit_product(num):
    product=1
    while num>0:
        product*=num%10
        num//=10
    return product
# Name: persistence
# Purpose: finds multiplicative persistence of a positive integer
# Inputs: num (int)
# Returns: persistence count (int)
def persistence(num):
    count=0
    while num>=10:
        num=digit_product(num)
        count+=1
    return count
# Name: max_persistence_in_range
# Purpose: finds the smallest number with the largest persistence in a range
# Inputs: start (int), end (int)
# Returns: number with largest persistence
def max_persistence_in_range(start, end):
    best_num = start
    best_persist = persistence(start)
    current = start
    while current <= end:
        current_persist = persistence(current)
        if current_persist > best_persist:
            best_persist = current_persist
            best_num = current
        current += 1
    return best_num

#testing

print(find_longer_list(['a','b','c','d',1,2,3], [2,4,'b','d','f']))
print(find_shorter_list(['a','b','c',1,2,3], [2,4,'b','d','f']))
print(find_common_elements(['a','b','c',1,2,3], [2,4,'b','d','f']))
