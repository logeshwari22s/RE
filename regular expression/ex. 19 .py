import re 
text = "my age is 21 years and i was bron in 2004"
result = re.findall(r"[^aeiou]",text)
                
print(result)
