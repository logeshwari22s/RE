import re 
text = "abc123"
result = re.findall(r"[a-z]",text)

print(result)