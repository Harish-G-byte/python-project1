with open("source.text","w")as f:
    f.write("Python is a simple and powerful programming language")
with open("source.txt","r")as src.open("destination.txt","w") as dest:
    content=src.read()
    dest.write(content)
print("File copied successfully from source.txt to destination.txt")

with open("source.txt","r")as f:
    text=f.read()
words=text.split()
print("\Total words:",len(word))
lontest_word=""
for word in words:
    if len(word)>len(longest_word):
        longest_word=word
print("longest word:",longet_word)
