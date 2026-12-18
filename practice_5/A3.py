text = input('Введите текст: ')
abreviatur = ''

words = text.split()

for word in words:
    if len(word) >= 3:
        abreviatur += word[0].upper()

print(abreviatur)