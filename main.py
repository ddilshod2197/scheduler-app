import schedule
import time
import threading

class Scheduler:
    def __init__(self):
        self.jobs = []

    def add_job(self, func, interval):
        self.jobs.append((func, interval))
        schedule.every(interval).seconds.do(func)

    def run(self):
        while True:
            schedule.run_pending()
            time.sleep(1)

def job1():
    print("Job 1 is running")

def job2():
    print("Job 2 is running")

scheduler = Scheduler()
scheduler.add_job(job1, 5)
scheduler.add_job(job2, 10)

thread = threading.Thread(target=scheduler.run)
thread.daemon = True
thread.start()

while True:
    time.sleep(1)
```

Bu kodda, `Scheduler` klassi yaratilib, unda `add_job` metodi qo'shilib, u yerda quyidagilar qilindi:

- `func` - quyidagi vazifani bajaradigan funksiya
- `interval` - vazifa bajarish muddati (soniyalar)

`run` metodi quyidagilar qiladi:

- `schedule.run_pending()` - quyidagi vazifalarni bajaradi
- `time.sleep(1)` - 1 soniyani kutib, keyin yana bajaradi

`job1` va `job2` funksiyalari quyidagilar qiladi:

- `print("Job 1 is running")` - "Job 1 is running" matnini chiqaradi
- `print("Job 2 is running")` - "Job 2 is running" matnini chiqaradi

`threading` moduli orqali `run` metodi alohida threadda bajariladi, bu esa quyidagilar uchun muhim:

- `thread.daemon = True` - threadni alohida threadda bajarish uchun
- `while True: time.sleep(1)` - quyidagi vazifalarni bajarish uchun

Bu kod quyidagilar uchun mo'ljallangan:

- Quyidagi vazifalarni quyidagilar muddatida bajarish uchun
- Vazifalarni alohida threadda bajarish uchun
- Vazifalarni bajarish uchun muhim bo'lgan threadni alohida threadda bajarish uchun
