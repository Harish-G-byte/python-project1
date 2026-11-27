a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
print("\n Before exchange: a=",a,"<b=",b)
a,b=b,a
print("after exchange:a=",a,",b=",b)
import math
x1=float(input("\n Enter x1:"))
y1=float(input("Enter y1:"))
x2=float(input("Enter x2:"))
y2=float(input("Enter y2:"))
distance=math.sqrt((x2-x1)**2+(y2-y1)**2)
print("distance betwee the points=",round(distance,2))
