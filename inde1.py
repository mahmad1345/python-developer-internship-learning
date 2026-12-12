import re
print("Hello World!")
name="Ahmad"
print(name)
print(name[0])
name = name.upper()
print("Welcome",name)

# import re

# text = "I bought 5 books and 10 pens"

# result = re.findall(r"\d+", text)

# print(result)

text = "My email is ahmad@gmail.com"

result = re.search(r"\w+@\w+.com", text)

if result:
    print(result.group())

text1="python    is    amazing"
result1=re.sub(r"\s+", " ", text1)
print(result1)