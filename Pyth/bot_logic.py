import random

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password
while True:
    user_input = input("Введите команду: ").lower()
    if user_input == "сгенерируй код":
        length = int(input("Введите длину пароля: "))
        password = gen_pass(length)
        print(f"Сгенерированный пароль: {password}")
    elif user_input == "выход":
        break
    else:
        print("Неизвестная команда. Попробуйте 'сгенерируй код' или 'выход'")