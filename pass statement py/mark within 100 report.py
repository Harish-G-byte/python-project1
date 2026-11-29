n = int(input("Enter number of students record: "))
names = []

for i in range(n):
    name = input("Enter student name: ")
    names.append(name)
    
    tam = float(input("Enter a tamil mark: "))
    while tam < 0 or tam > 100:
        print("Invalid mark! Enter a mark between 0 and 100.")
        tam = float(input("Enter a tamil mark: "))
        
    eng = float(input("Enter a english mark: "))
    while eng < 0 or eng > 100:
        print("Invalid mark! Enter a mark between 0 and 100.")
        eng = float(input("Enter a english mark: "))
        
    maths = float(input("Enter a maths mark: "))
    while maths < 0 or maths > 100:
        print("Invalid mark! Enter a mark between 0 and 100.")
        maths = float(input("Enter a maths mark: "))
        
    sci = float(input("Enter a science mark: "))
    while sci < 0 or sci > 100:
        print("Invalid mark! Enter a mark between 0 and 100.")
        sci = float(input("Enter a science mark: "))
        
    soc = float(input("Enter a social mark: "))
    while soc < 0 or soc > 100:
        print("Invalid mark! Enter a mark between 0 and 100.")
        soc = float(input("Enter a social mark: "))
    
    total = tam + eng + maths + sci + soc
    average = total / 5
    
    print("---------------------------------------")
    print("Student Name:", name)
    print("Tamil =", tam)
    print("English =", eng)
    print("Maths =", maths)
    print("Science =", sci)
    print("Social =", soc)
    print("---------------------------------------")
    print("Total mark =", total)
    print("Average =", average)
    
    if tam >= 35 and eng >= 35 and maths >= 35 and sci >= 35 and soc >= 35:
        print("Result = PASS")
    else:
        print("Result = FAIL")
    print("---------------------------------------")
