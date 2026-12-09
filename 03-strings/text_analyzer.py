sentence = input("Enter a sentence: ")

characters = len(sentence)


Upper = sentence.upper()

lower = sentence.lower()

title = sentence.title()
a_count = sentence.lower().count("a")

print(f"Characters: {characters}")
print(f"UpperCase: {Upper}")
print(f"LowerCase: {lower}")
print(f"title: {title}")
print(f" a appears {a_count} times")
