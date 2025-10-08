import math
import random
import string
message = input("Введіть повідомлення для шифрування: ")
length = len(message)
N = math.ceil(math.sqrt(length))
extra_chars = ''.join(random.choice(string.ascii_letters + string.digits + "!@#$%^&*") for _ in range(N * N - length))
message += extra_chars
parts = [message[i:i + N] for i in range(0, len(message), N)]
print("\nЗашифроване повідомлення:")
for i in range(N):
    for j in range(N):
        print(parts[j][i], end="")
    print()