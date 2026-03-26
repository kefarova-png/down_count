def input_and_stripping():
    while True:
        try:
            number = int(input("Введите целое положительное число: ").strip())
            if number <= 0:
                print("Введённое число не является положительным. \nПопробуйте еще раз.")
            else:
                return number
        except ValueError:
            print("Пожалуйста, при вводе числа используйте только цифры. \nПопробуйте еще раз.")

def count_to_0(number):
    while number >= 0:
        print(number)
        number -=1


number = input_and_stripping()
count_to_0(number)