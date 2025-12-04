def convert_to_base(n, base):
    cifry = "0123456789ABCDEF"
    if n < base:
        return cifry[n]
    else:
        return convert_to_base(n // base, base) + cifry[n % base]

def main():
    input_number = int(input("Введите число для перевода: "))
    input_base = int(input("Введите основание системы счисления: "))

    if not (2 <= input_base <= 16):
        print("Основание должно быть от 2 до 16.")
    else:
        result = convert_to_base(input_number, input_base)
        print(f"Число {input_number} в системе с основанием {input_base} равно {result}")

if __name__ == "__main__":
    main()
