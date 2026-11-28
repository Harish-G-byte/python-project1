n=int(input("Enter number of rows:"))
print("\nNumber pattern:")
for i in range(1,n+1):
    for i in range(1,i+1):
        print(i,end="")
    print()
print("\nPyramid Pattern:")
for i in range(1,n+1):
    print(""*(n-i)+"*"*(2*i-1))
print("\nInverted pyramid pattern:")
for i in range(n,0,-1):
    print(""*(n-i)+"*"*(2*i-1))
    
    
      
