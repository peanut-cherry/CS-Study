"""다섯 가지 스케줄링을 같은 손님 4명으로 비교 (1분 단위 시뮬레이션)"""
from collections import deque

JOBS = [("P1", 0, 8), ("P2", 1, 4), ("P3", 2, 2), ("P4", 3, 1)]


def simulate(jobs, algo, q=2, levels=(1, 2, 4)):
    """1분마다 누가 창구를 썼는지 기록한 리스트를 돌려줌. MLFQ는 (이름, 줄 번호)"""
    arrive = {n: a for n, a, _ in jobs}
    left = {n: b for n, _, b in jobs}
    queues = [deque() for _ in (levels if algo == "MLFQ" else (0,))]
    now, cur, lv, used, log = 0, None, 0, 0, []
    while any(left.values()):
        for n, a, _ in jobs:                       # 새 손님은 맨 위 줄로
            if a == now:
                queues[0].append(n)
        if cur:                                    # 지금 손님을 계속 둘지
            limit = {"RR": q, "MLFQ": levels[lv]}.get(algo)
            if left[cur] == 0:
                cur = None
            elif limit and used == limit:          # 시간을 다 씀 → 뒤로 (MLFQ는 아래 줄로)
                lv = min(lv + 1, len(queues) - 1)
                queues[lv].append(cur)
                cur = None
            elif algo == "SRTF" and queues[0] and min(left[n] for n in queues[0]) < left[cur]:
                queues[0].append(cur)              # 더 짧은 손님에게 양보
                cur = None
            elif algo == "MLFQ" and any(queues[:lv]):
                queues[lv].append(cur)             # 윗줄에 손님이 오면 양보
                cur = None
        if cur is None:
            lv = next((i for i, qu in enumerate(queues) if qu), None)
            if lv is None:                         # 줄이 비어 있음
                log.append(None); now += 1; lv = 0
                continue
            if algo in ("SJF", "SRTF"):
                cur = min(queues[0], key=lambda n: (left[n], arrive[n]))
                queues[0].remove(cur)
            else:
                cur = queues[lv].popleft()
            used = 0
        log.append((cur, lv)); left[cur] -= 1; used += 1; now += 1
    return log


def stats(jobs, log):
    """손님별 (대기 시간, 응답 시간, 반환 시간)"""
    out = {}
    for n, a, b in jobs:
        ts = [t for t, x in enumerate(log) if x and x[0] == n]
        turnaround = ts[-1] + 1 - a
        out[n] = (turnaround - b, ts[0] - a, turnaround)
    return out


if __name__ == "__main__":
    for algo in ("FCFS", "SJF", "SRTF", "RR", "MLFQ"):
        log = simulate(JOBS, algo)
        st = stats(JOBS, log).values()
        avg = [sum(c) / len(JOBS) for c in zip(*st)]
        print(f"{algo:5}", " ".join(x[0][1] if x else "-" for x in log),
              f"| 평균 대기 {avg[0]:.2f}  응답 {avg[1]:.2f}  반환 {avg[2]:.2f}")
