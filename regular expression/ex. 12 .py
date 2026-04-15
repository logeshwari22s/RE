import re 
text = "ABC123"
result = re.findall(r"[A-Z]",text)

print(result)