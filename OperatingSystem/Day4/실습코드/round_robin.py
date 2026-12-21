from collections import deque

jobs = [("P1", 0, 8), ("P2", 1, 4), ("P3", 2, 2), ("P4", 3, 1)]

def round_robin(jobs, q):                    # q = 타임 슬라이스
    coming, queue = deque(jobs), deque()     # 아직 안 온 손님, 준비 큐
    now, turns, waits = 0, 0, []
    while coming or queue:
        if not queue:                        # 줄이 비면 다음 손님 입장
            queue.append(coming.popleft())
            now = max(now, queue[0][1])
        name, arrive, left = queue.popleft() # 맨 앞 손님 차례
        use = min(q, left)                   # 최대 q분만
        now, left, turns = now + use, left - use, turns + 1
        while coming and coming[0][1] <= now:
            queue.append(coming.popleft())   # 그사이 온 손님 줄 서기
        if left:
            queue.append((name, arrive, left))  # 덜 끝났으면 맨 뒤로
        else:
            burst = next(j[2] for j in jobs if j[0] == name)
            waits.append(now - arrive - burst)
    print(f"q={q}: 평균 대기 {sum(waits) / len(waits):.2f}, 창구 배정 {turns}번")

for q in (1, 2, 4, 8):
    round_robin(jobs, q)
