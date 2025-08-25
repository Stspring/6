
import multiprocessing
import time
import random

def manufacturer(queue, data):
    for item in data:
        queue.put(item)
        print(f"Производитель: {item}")
        time.sleep(0.2)
    queue.put(None)

def consumer(queue):
    while True:
        item = queue.get()
        if item is None:
            break
        print(f"Потребитель: {item}")
        time.sleep(0.5)

def ex_2():
    user_input = int(input("Какое количество данных производители должны сгенерировать (Введите число): "))
    list = [random.randint(1, 7) for _ in range(user_input)]
    queue = multiprocessing.Queue(maxsize=10)

    execution_man = multiprocessing.Process(target=manufacturer, args=(queue, list))
    execution_man.start()

    execution_cons = multiprocessing.Process(target=consumer, args=(queue,))
    execution_cons.start()

    execution_man.join()
    queue.put(None)
    execution_cons.join()

