letter = input("Enter a capital letter: ").upper()

ascii = ord(letter)

ascii += 3

if ascii > 90:
    ascii -= 26

print(f"The modified letter is: {chr(ascii)}")