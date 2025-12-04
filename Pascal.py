def pascal_triangle(n):
    if n == 1:
        return [[1]]
    else:
        triangle = pascal_triangle(n - 1)
        prev_row = triangle[-1]

    new_row = [1]
    for i in range(len(prev_row) - 1):
        new_row.append(prev_row[i] + prev_row[i + 1])
    new_row.append(1)

    triangle.append(new_row)
    return triangle

def main():
    input_1 = int(input("Введите количество уровней треугольника Паскаля: "))
    triangle = pascal_triangle(input_1)

    print(f"Треугольник Паскаля до {input_1}-го уровня:")
    for row in triangle:
        print(row)

if __name__ == "__main__":
    main()
