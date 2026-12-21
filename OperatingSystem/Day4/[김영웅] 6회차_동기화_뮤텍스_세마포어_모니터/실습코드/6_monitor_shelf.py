import threading, time

class BreadShelf:                          # 모니터: 데이터 + 자물쇠 + 대기실
    def __init__(self, size):
        self.items, self.size = [], size
        self.cond = threading.Condition()  # 자물쇠와 대기실이 한 세트

    def put(self, bread):
        with self.cond:                    # 자물쇠 잠그고 입장
            while len(self.items) == self.size:
                print("  진열대 꽉 참 → 제빵사 대기")
                self.cond.wait()           # 자물쇠 풀고 대기
            self.items.append(bread)
            print(f"제빵사: {bread} 진열 {self.items}")
            self.cond.notify_all()         # 기다리는 스레드 깨우기

    def take(self):
        with self.cond:
            while not self.items:
                print("  진열대 비었음 → 손님 대기")
                self.cond.wait()
            bread = self.items.pop(0)
            print(f"손님: {bread} 구매 {self.items}")
            self.cond.notify_all()
            return bread

shelf = BreadShelf(size=2)

def baker():
    for i in range(1, 5):
        shelf.put(f"빵{i}")

def customer():
    for _ in range(4):
        time.sleep(0.5)                    # 천천히 고르는 손님
        shelf.take()

threads = [threading.Thread(target=baker), threading.Thread(target=customer)]
for t in threads: t.start()
for t in threads: t.join()
