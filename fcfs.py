processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

# Sort by arrival time
processes.sort(key=lambda x: x[1])

time = 0
total_wt = 0
total_tat = 0

print("FCFS")
print("PID AT BT PR CT WT TAT")

for p in processes:
    pid, at, bt, pr = p

    time = max(time, at)
    ct = time + bt
    tat = ct - at
    wt = tat - bt

    time = ct
    total_wt += wt
    total_tat += tat

    print(pid, at, bt, pr, ct, wt, tat)

print("Average WT:", total_wt / len(processes))
print("Average TAT:", total_tat / len(processes))