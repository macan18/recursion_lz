def partitions(n, max_num=None):
    if max_num is None:
        max_num = n
    if n == 0:
        return [[]]
    result = []
    
    for i in range(min(n, max_num), 0, -1):
        for p in partitions(n - i, i):
            result.append([i] + p)
    return result

def main():
    input_1 = int(input("Введите число для разбиения: "))
    print(f"Все разбиения числа {input_1}:")
    for part in partitions(input_1):
        print(part)

if __name__ == "__main__":
    main()
