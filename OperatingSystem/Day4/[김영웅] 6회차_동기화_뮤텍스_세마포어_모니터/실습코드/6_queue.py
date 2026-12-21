import threading, queue, time

shelf = queue.Queue(maxsize=2)      # 자물쇠와 대기실이 안에 들어 있음

def baker():
    for i in range(1, 5):
        shelf.put(f"빵{i}")         # 꽉 차면 알아서 대기
        print(f"제빵사: 빵{i} 진열")

def customer():
    for _ in range(4):
        time.sleep(0.5)
        print("손님:", shelf.get(), "구매")   # 비면 알아서 대기

threads = [threading.Thread(target=baker), threading.Thread(target=customer)]
for t in threads: t.start()
for t in threads: t.join()
