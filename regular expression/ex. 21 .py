import re 
text = "i have 2 apples and i have 5 bananas.my friend have 7 mangoes"
result = re.findall(r"have",text)
                
print(result)
