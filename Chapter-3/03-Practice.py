a = input("Enter your name: ")
print(f"Good Moring {a}")

letter = '''Dear <|Name|>,
You are selected!
Date: <|Date|>'''



print(letter.replace("<|Name|>",a).replace("<|Date|>","04/06/2026"))