text = input('Введите текст: ')

while '(' in text:
    right = text.find(')')
    left = text.find('(')
    text = text.replace(text[left:right + 1], '')
text = text.replace("  ", " ")
print(text)