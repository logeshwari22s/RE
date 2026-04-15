import re 
text = "apple ball cat"
result = re.findall(r"[abc]",text)

print(result)