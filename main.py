from Exercise_1 import ex_1
from Exercise_2 import ex_2
from Exercise_3 import ex_3

def menu():
    print("Выберите программу для запуска:")
    print("1 — Проверка доступности IP-адресов")
    print("2 — Производитель-Потребитель с очередью")
    print("3 — Асинхронный генератор")
    choice = input("Ваш выбор: ")

    if choice == '1':
        ex_1()
    elif choice == '2':
        ex_2()
    elif choice == '3':
        ex_3()
    else:
        print("Пока в разработке")

if __name__ == "__main__":
    menu()
