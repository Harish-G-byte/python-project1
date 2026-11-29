class parrot:
    name=""
    age=0
parrot1=parrot()
parrot1.name="blue"
parrot1.age=10
parrot2=parrot
parrot2.name="Woo"
parrot2.age=15
print(f"{parrot1.name} is {parrot1.age} years old")
print(f"{parrot2.name} is {parrot2.age} years old")
