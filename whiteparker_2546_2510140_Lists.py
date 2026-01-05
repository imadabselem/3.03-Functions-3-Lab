
##function contracts##


##Name: longlist(list1, list2)
##Purpose:return longer list, return first if same length
##Input(s): two lists
##Returns(s): one list

##Name: shortlist(list1, list2)
##Purpose:return shorter list, return first if same length
##Input(s): two lists
##Returns(s): one list

##Name: findcommon(list1, list2)
##Purpose:returns list containing elements shared between the lists
##Input(s): two lists
##Returns(s): one list


##function definitions##


def longlist(list1, list2):
    if len(list1) >= len(list2):
        return list1
    else:
        return list2

def shortlist(list1, list2):
    if len(list1) <= len(list2):
        return list1
    else:
        return list2

def findcommon(list1, list2):
    if not list1:
        return []
    commonlist = findcommon(list1[1:], list2)
    if list1[0] in list2 and list1[0] not in commonlist:
        return [list1[0]] + commonlist
    else:
        return commonlist
