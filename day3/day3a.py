matrix = []
totalSquares = 0

def countSqaresForPoint(i, j, matrix):
    count = 0
    n = 1
    while i+n < len(matrix) and j+n < len(matrix[0]):
        if matrix[i+n][j] == "#" and matrix[i][j+n] == "#" and matrix[i+n][j+n] == "#":
            count += 1
        n += 1
    return count

with open("day3a_input.txt", "r", encoding="utf-8") as file: 
    for line in file:
          matrix.append(line)

# print(matrix)

for i, line in enumerate(matrix):
    for j, char in enumerate(line):
        if char == "#":
          totalSquares += countSqaresForPoint(i, j, matrix)

print(totalSquares)