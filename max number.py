def findmaxnum(lst):
    maxnum=lst[0]
    for n in lst:
        if maxnum<n:
            maxnum=n
    print(maxnum)
findmaxnum([1,2,3,4,5,])
