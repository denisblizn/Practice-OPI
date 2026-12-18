count = 0
text = input('Введите текст: ')

text = text.replace('.', '\n').replace('?', '\n').replace('!', '\n') #без пробела
text = text.replace('. ', '\n').replace('? ', '\n').replace('! ', '\n') #с пробелом
while '\n ' in text:
    text = text.replace('\n ', '\n')
text = text.strip()
count = text.count('\n') + 1
print(text)
print(f'Предложений в тексте: {count}')