import threading

count = 0

def work():
    global count
    for _ in range(1_000_000):
        count += 1             # 한 줄이지만 실제로는 3단계

threads = [threading.Thread(target=work) for _ in range(2)]
for t in threads: t.start()
for t in threads: t.join()
print(f"기대: 2,000,000  실제: {count:,}")
