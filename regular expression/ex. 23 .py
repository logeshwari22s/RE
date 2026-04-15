import re
text = "my number is 1234567890"
print(re.sub(r"\d","x",text))