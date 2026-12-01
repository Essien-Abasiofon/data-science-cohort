while True:
    height = int(input("Height: "))

    if 1 <= height <= 8:
        break

for i in range(height):
    print(" " * (height - i - 1) + "#" * (i + 1) + "  " + "#" * (i + 1))