total = 0.0
over = 0

for i in range(10):
    weight = float(input(f"Enter the weight of parcel {i + 1}: "))
    if weight > 20:
        over += 1
    total += weight

print(f"Total weight: {total}")
print(f"Number of parcels over 20kg: {over}")