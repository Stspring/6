import threading
import time

class ProcessManager:
    
    def __init__(self):
        self.list_thread = []
    
    def execution_t(self):

        for number_step in range(1, 51):
            time.sleep(2)
    
    def show_progress(self):

        for сhanges in range(1, 51):
            print(f'Выполнено: {сhanges}/50')
            time.sleep(2)
    
    def start_proc(self):

        print('Инициализация процесса...')

        work_thread = threading.Thread(target=self.execution_t)
        work_thread.start()
        self.list_thread.append(work_thread)
        
        progress_thread = threading.Thread(target=self.show_progress)
        progress_thread.start()
        self.list_thread.append(progress_thread)
        
        for thread in self.list_thread:
            thread.join()
        
        print("Обработка завершена успешно.")

if __name__ == "__main__":
    manager = ProcessManager()
    manager.start_proc()



