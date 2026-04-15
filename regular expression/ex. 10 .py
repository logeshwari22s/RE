import re 
text = "my name is anisha"
result = re.findall("anisha$",text)

print(result)