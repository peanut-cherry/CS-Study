import threading

count = 0

def add_one(n):
    return n + 1

def work():
    global count
    for _ in range(1_000_000):
        count = add_one(count)     # 읽기 → 더하기 → 쓰기

threads = [threading.Thread(target=work) for _ in range(2)]
for t in threads: t.start()
for t in threads: t.join()
print(f"기대: 2,000,000  실제: {count:,}")
