def get_triangle(rows: int):
    triangle = [[1]]
    for i in range(1, rows):
        prev_row = triangle[-1]
        row = [1] + [prev_row[i] + prev_row[i + 1] for i in range(len(prev_row) - 1)] + [1]
        triangle.append(row)
    return triangle

for row in get_triangle(5):
    print(row)
