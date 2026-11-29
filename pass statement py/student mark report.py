n=int(input('Enter number of students record:'))
names=[]
for i in range(n):
    name=input("\nEnter name of the student:")
    names.append(name)
    tam=float(input("Enter a tamil mark:"))
    eng=float(input("Enter a english mark:"))
    maths=float(input("Enter a maths mark:"))
    sci=float(input("Enter a science mark:"))
    soc=float(input("Enter a social mark:"))
    total=tam+eng+maths+sci+soc
    average=total/5
    print("--------------------------------------------------------")
    print("Student Name:", name)
    print("Tamil=",tam)
    print("English=",eng)
    print("Maths=",maths)
    print("Science",sci)
    print("Social",soc)
    print("----------------------------------------")
    print("Total mark=",total)
    print("----------------------------------------")
    print("--------------------------------------------------------")
    if tam>=35 and eng>=35 and maths>=35 and sci>=35 and soc>=35:
        print("Result=PASS")
    else:
        print("Result=FAIL")
    



        
