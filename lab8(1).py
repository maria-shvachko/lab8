words = []
print("Введіть слова по одному в рядок (порожній рядок — кінець вводу):")
while True:
    word = input("Слово: ").strip()
    if word == "":
        break
    words.append(word)
if words:
    unique_words = list(dict.fromkeys(words))
    result = " ".join(unique_words)
    print("\nРезультат:")
    print(result)
else:
    print("Список порожній!")
