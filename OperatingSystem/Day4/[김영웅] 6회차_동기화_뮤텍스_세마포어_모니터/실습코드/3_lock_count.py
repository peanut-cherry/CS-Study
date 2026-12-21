import threading

count = 0
lock = threading.Lock()            # 열쇠 하나

def add_one(n):
    return n + 1

def work():
    global count
    for _ in range(1_000_000):
        with lock:                 # 잠그고, 나가면 자동으로 풀림
            count = add_one(count)

threads = [threading.Thread(target=work) for _ in range(2)]
for t in threads: t.start()
for t in threads: t.join()
print(f"기대: 2,000,000  실제: {count:,}")
