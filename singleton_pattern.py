import threading
import json
import os

class Logger:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        # Реализация Double-Checked Locking для потокобезопасности
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(Logger, cls).__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self.log_file = "app.log"
        self.level = "INFO"  # По умолчанию
        self._initialized = True

    def set_config(self, level, file_path):
        self.level = level
        self.log_file = file_path

    def log(self, message, level):
        levels = {"INFO": 1, "WARNING": 2, "ERROR": 3}
        if levels.get(level, 0) >= levels.get(self.level, 0):
            with self._lock:
                with open(self.log_file, "a", encoding="utf-8") as f:
                    f.write(f"[{level}] {message}\n")

# Тестирование
if __name__ == "__main__":
    def worker(num):
        lg = Logger()
        lg.log(f"Сообщение от потока {num}", "ERROR")

    threads = []
    for i in range(5):
        t = threading.Thread(target=worker, args=(i,))
        threads.append(t)
        t.start()