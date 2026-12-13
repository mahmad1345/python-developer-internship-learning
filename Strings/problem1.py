# ==> chaining of .replace function
a=input("Enter your name:")
b=input("Enter Date:")
letter='''Dear <|Name|>!,
You are selected,
<|Date|>'''
print(letter.replace("<|Name|>", a ).replace("<|Date|>", b))
