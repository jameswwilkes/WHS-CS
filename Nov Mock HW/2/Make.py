password = input("Enter a password: ")

upper = 0
number = 0

for i in range(len(password)):
    if ord(password[i]) >= 65 and ord(password[i]) <= 90:
        upper += 1
    if ord(password[i]) >= 48 and ord(password[i]) <= 57:
        number += 1

if upper >= 1 and number >= 1:
    print("Strong")

else:
    print("Weak")