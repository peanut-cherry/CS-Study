import threading, time

parking = threading.Semaphore(2)     # 빈자리 2개
start = time.time()

def car(name):
    with parking:                    # 빈자리 -1 (0이면 대기)
        print(f"{time.time() - start:.0f}초: {name} 입차")
        time.sleep(1)                # 1초 주차
    # with를 나가면 빈자리 +1

threads = [threading.Thread(target=car, args=(f"차{i}",))
           for i in range(1, 6)]
for t in threads: t.start()
for t in threads: t.join()
print(f"전체 {time.time() - start:.0f}초")
