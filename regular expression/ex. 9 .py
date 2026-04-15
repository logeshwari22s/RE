import re 
text = "abbc aabc abbc"
result = re.findall("ab*c",text)

print(result)