import threading, time

N = 2_000_000
lock = threading.Lock()

def no_lock():
    c = 0
    for _ in range(N):
        c += 1

def with_lock():
    c = 0
    for _ in range(N):
        with lock:
            c += 1

for name, f in [("자물쇠 없음", no_lock), ("자물쇠 있음", with_lock)]:
    best = []
    for _ in range(7):
        t = time.perf_counter(); f(); best.append(time.perf_counter() - t)
    print(f"{name}: {sorted(best)[3]:.2f}초")      # 7번 중 가운데 값
