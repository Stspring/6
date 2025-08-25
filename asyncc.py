# Импорт необходимых библиотек
import asyncio


class Asynс:

    def __init__(self):
        self.delay = 3

    # Асинхронная функция с задержкой и исключением
    async def task_error(self):

        await asyncio.sleep(self.delay)
        raise ValueError("Что-то пошло не так!")

    # Функция, обрабатывающая исключение
    async def handler(self):

        print("Запуск процесса")

        try:
            result = await self.task_error()
            print(f"Результат: {result}")
        except ValueError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Неожиданная ошибка")

        print("Программа завершена")



if __name__ == "__main__":
    process = Asynс()
    asyncio.run(process.handler())




import asyncio


class AsyncManager:

    def __init__(self):
        self.wait_time = 3

    async def failing_operation(self):
        """Операция с задержкой, которая генерирует исключение"""
        await asyncio.sleep(self.wait_time)
        raise ValueError("Произошла непредвиденная ошибка!")

    async def execute_with_handling(self):
        """Выполнение операции с обработкой исключений"""
        
        print("Инициализация выполнения")

        try:
            outcome = await self.failing_operation()
            print(f"Полученный результат: {outcome}")
        except ValueError as error:
            print(f"Перехваченная ошибка: {error}")
        except Exception as error:
            print(f"Непредвиденное исключение")

        print("Выполнение завершено")



if __name__ == "__main__":
    manager = AsyncManager()
    asyncio.run(manager.execute_with_handling())