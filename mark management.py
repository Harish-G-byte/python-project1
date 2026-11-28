n=int(input("Enter number of students:"))
names=[]
marks=[]
for i in range(n):
    name=input("\nEnter student name:")
    mark =float(input("Enter marks:"))
    names.append(name)
    marks.append(mark)
    records=list(zip(names,marks))# list of tuples(name,mark)
    total=sum(marks)
    average=total/n
    print("\nStudnt Records:")
    print("{:<15}{:<10}".format("Name","Marks"))
    for record in records:
        print("{:<15}{:<10}".format(record[0],record[1]))
    print("\nTotal Marks:",total)
    print("Average Marks:",round(average,2))
