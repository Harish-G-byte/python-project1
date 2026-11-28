def largest(lst):
    max_val=lst[0]
    for val in lst:
        if val>max_val:
            max_val=val
    return max_val
numbers=list(map(int,input("\nEnter numbers each number separated by space:").split()))
print("Largest number is",largest(numbers))
