
dictionary = {}

while True:
    key = input("Введіть ключ або 'stop' для завершення: ")
    
    if key == "stop":
        break
        
    value = input("Введіть значення: ")
    dictionary[key] = value

count = len(dictionary)

print("Кількість елементів у словнику:", count)

if count == 0:
    print("Ключів словника: немає")
else:
    print("Ключі словника:", list(dictionary.keys()))

