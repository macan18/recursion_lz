def gcd(a, b):
    # Если b равно 0, НОД равен a
    if b == 0:
        return a
    else:
        return gcd(b, int(a) % int(b))

def main():
    print("Введите первое число:")
    input_1 = int(input())
    print("Введите второе число:")
    input_2 = int(input())
    result = gcd(input_1, input_2)
    print("НОД ваших введенных чисел равен:", result)

if __name__ == "__main__":
    main()


