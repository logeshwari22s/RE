import re
 
text = "i live in chennai"
pattern = "chennai"
result = re.search(pattern,text)

if result:
    print("match found")
else:
    print("not found")