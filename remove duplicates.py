def removeDuplicate(lst):
    return list(set(lst))
print(removeDuplicate(['a','a','b','c']))
#check if a number is even or odd
def checknum(num):
    if num%2==0:
        return "Even"
    else:
        return "Odd"
print("The number is:",checknum(4))
print("The number is:",checknum(7))
