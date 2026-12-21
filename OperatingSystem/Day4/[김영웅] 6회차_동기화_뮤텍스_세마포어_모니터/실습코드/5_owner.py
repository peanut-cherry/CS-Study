import threading

def try_release(name, lock):
    try:
        lock.release()
        print(f"{name}: 다른 스레드가 풀었음")
    except RuntimeError as e:
        print(f"{name}: 에러 {e}")

for name, lock in [("Semaphore(1)", threading.Semaphore(1)), ("Lock", threading.Lock()), ("RLock", threading.RLock())]:
    lock.acquire()                                  # 메인 스레드가 잠금
    t = threading.Thread(target=try_release, args=(name, lock))
    t.start(); t.join()                             # 다른 스레드가 풀기 시도
