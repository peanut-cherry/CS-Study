import threading, time

using = False                      # 화장실 사용 중 표시

def enter(name):
    global using
    while using:                   # 1. 비었는지 확인
        pass
    time.sleep(0.1)                # 확인과 표시 사이에 다른 스레드로 전환
    using = True                   # 2. 사용 중 표시
    print(f"{name} 입장")
    time.sleep(0.5)
    print(f"{name} 퇴장")
    using = False

threads = [threading.Thread(target=enter, args=(n,)) for n in ["스레드 A", "스레드 B"]]
for t in threads: t.start()
for t in threads: t.join()
