import re 
text = input()
result = re.findall(r"[aeiou]",text)
                
print(result)
