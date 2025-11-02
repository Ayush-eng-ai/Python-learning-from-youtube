letter = '''Dear <|NAME|>,
You are selected!
Date: <|DATE|>'''
print(letter.replace("<|NAME|>", "Ayush").replace("<|DATE|>", "20/10/2020"))