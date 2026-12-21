import threading, time

balance = 10_000
lock = threading.Lock()

def deposit(amount):
    global balance
    with lock:                     # 임계 구역 시작
        old = balance              # 1. 읽기
        time.sleep(0.1)            # 2. 계산하는 사이 다른 스레드로 전환
        balance = old + amount     # 3. 쓰기

threads = [threading.Thread(target=deposit, args=(5_000,)) for _ in range(2)]
for t in threads: t.start()
for t in threads: t.join()
print("최종 잔고:", balance)
