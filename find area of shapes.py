def area_circle(r):
    return 3.14159*r*r
def area_rectangle(l,b):
    return l*b
def area_triangle(b,h):
    return 0.5*b*h
r=float(input("\nEnter radius of circle:"))
print("Area of circle=",round(area_circle(r),2))
l,b=map(float,input("Enter the length and breadth of the recatangle:").split())
print("Area of rectangle=",area_rectangle(l,b))
b,h=map(float,input("Enter the base and height of the triangle:").split())
print("Area of Triangle=",area_triangle(b,h))

