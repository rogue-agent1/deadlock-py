#!/usr/bin/env python3
"""Deadlock detection using resource allocation graph."""
import argparse,json
def detect_deadlock(processes,resources,allocation,request):
    n=len(processes);m=len(resources)
    available=[resources[j]-sum(allocation[i][j] for i in range(n)) for j in range(m)]
    finished=[False]*n;work=available[:]
    while True:
        found=False
        for i in range(n):
            if not finished[i] and all(request[i][j]<=work[j] for j in range(m)):
                work=[work[j]+allocation[i][j] for j in range(m)];finished[i]=True;found=True
        if not found: break
    deadlocked=[processes[i] for i in range(n) if not finished[i]]
    return deadlocked
def main():
    p=argparse.ArgumentParser();p.add_argument("file")
    a=p.parse_args();data=json.load(open(a.file))
    dl=detect_deadlock(data["processes"],data["resources"],data["allocation"],data["request"])
    if dl: print(f"DEADLOCK detected! Processes: {', '.join(dl)}")
    else: print("No deadlock")
if __name__=="__main__": main()
