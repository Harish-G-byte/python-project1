text=input("Enter a string:")
reversed_text=text[::-1]
print("Reversed string:",reversed_text)
if text==reversed_text:
    print(text,"is a Palidrome")
else:
    print(text,"is not a palidrome")
print("Total characters:",len(text))
ch=input("Enter a character to count its occureces:")
print("Occurences of ",ch,":",text.count(ch))
old_ch=input("Enter character / substring to replace:")
new_ch=input("Enter new character / substring:")
replaced_text=text.replace(old_ch,new_ch)
print("String after replacement:",replaced_text)
