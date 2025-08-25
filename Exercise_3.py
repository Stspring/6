import asyncio
import random

number = 1

async def creation_random():
    global number
    while True:
        random_step = random.randint(1, 333)
        number = min(number + random_step, 1_000_000)
        await asyncio.sleep(0.1)
        print(f"Ваше число: {number}")

async def main_generator():
    start_time = asyncio.get_event_loop().time()
    current_tasks = [asyncio.create_task(creation_random())]

    while asyncio.get_event_loop().time() - start_time < 15:
        await asyncio.sleep(0.1)

    for task in current_tasks:
        task.cancel()

def ex_3():
    asyncio.run(main_generator())





