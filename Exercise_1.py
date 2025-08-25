import subprocess
import threading
import time

def ping(ip):
    result = subprocess.run(["ping", "-n", "1", ip], capture_output=True)
    print(f"{ip} is {'up' if result.returncode == 1 else 'down'}")
    
Ip = ["192.168.34.57", "10.25.143.211",
       "172.16.89.102", "203.45.77.188",
       "87.123.56.44", "54.210.98.33",
       "45.67.201.145", "119.45.233.17",
       "66.150.21.89",  "134.67.240.3"]

def sequential_check(Ip):
    start_time = time.time()
    for ip in Ip:
        ping(ip)
    check_time = time.time() - start_time
    print(f"Последовательная проверка занимает: {check_time:.2f} секунд  \n")
    return check_time

def parallel_check(Ip):
    threads = []
    start_time_par = time.time()
    for ip in Ip:
        thread = threading.Thread(target=ping, args=(ip,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()
    total_time = time.time() - start_time_par
    print(f"Исследование с использованием потоков занимает: {total_time:.2f} секунд\n")
    return total_time

def ex_1():
    check_time = sequential_check(Ip)
    total_time = parallel_check(Ip)
    print(f"Разница между методами: {check_time - total_time:.2f} секунд")


