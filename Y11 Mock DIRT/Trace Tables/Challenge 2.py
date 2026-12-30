grid = [ [14, 9], [22, 18] ]
i = 0
low = 99
size = 2

while i < size:
    j = 0
    rowMin = 99
    while j < size:
        if grid[i][j] < rowMin:
            rowMin = grid[i][j]
        j = j + 1
    if rowMin < low:
        low = rowMin
    i = i + 1
print(low)