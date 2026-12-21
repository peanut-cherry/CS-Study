import threading, time

items = []
cond = threading.Condition()

def customer(name):
    with cond:
        if not items:              # 잘못된 코드: while이어야 함
            cond.wait()
        try:
            print(f"{name}: {items.pop(0)} 구매")
        except IndexError:
            print(f"{name}: 에러! 깨어났는데 진열대가 비어 있음")

threads = [threading.Thread(target=customer, args=(f"손님{i}",)) for i in (1, 2)]
for t in threads: t.start()
time.sleep(0.2)                    # 둘 다 대기실에 들어갈 시간
with cond:
    items.append("빵1")            # 빵은 하나뿐
    cond.notify_all()              # 둘 다 깨움
for t in threads: t.join()
