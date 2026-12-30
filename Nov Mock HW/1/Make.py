score = 0
high = 0
total = 0

while score != -1:
    score = int(input("Enter a score (-1 to quit): "))
    if score < 0 or score > 50:
        print("Invalid score. Please enter a score between 0 and 50.")
    else:
        total += score
        if score > high:
            high = score

print(f"Total: {total}")
print(f"High score: {high}")