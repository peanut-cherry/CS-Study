# (이름, 도착 시각, 업무 시간)
jobs = [("P1", 0, 8), ("P2", 1, 4), ("P3", 2, 2), ("P4", 3, 1)]

def run(jobs, rule):                # rule: 누구를 먼저 고를지 정하는 규칙
    left, now, waits = list(jobs), 0, []
    while left:
        ready = [j for j in left if j[1] <= now]   # 이미 도착한 손님 = 준비 큐
        if not ready:                              # 아무도 없으면 1분 쉼
            now += 1
            continue
        job = min(ready, key=rule)                 # 스케줄러가 한 명 고름
        name, arrive, burst = job
        waits.append(now - arrive)                 # 기다린 시간
        print(f"{name}({now}~{now + burst})", end=" ")
        now += burst
        left.remove(job)
    print("→ 평균 대기", sum(waits) / len(waits))

run(jobs, rule=lambda j: j[1])      # FCFS: 도착이 빠른 순
run(jobs, rule=lambda j: j[2])      # SJF : 업무가 짧은 순
