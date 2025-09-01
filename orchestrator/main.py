#!/usr/bin/env python3
import asyncio, subprocess, os
from settings import SERVERS, DATA_DIR
from rich import print

procs = []

def start_servers():
    for name, cmd in SERVERS.items():
        print(f"starting {name} -> {cmd}")
        p = subprocess.Popen(cmd, cwd="/app", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        procs.append((name, p))

def stop_servers():
    for name, p in procs:
        try:
            p.terminate()
        except Exception:
            pass

def tail_output():
    for name, p in procs:
        if p.stdout:
            line = p.stdout.readline()
            if line:
                print(f"[{name}] {line.decode().rstrip()}")

async def demo_workflow():
    await asyncio.sleep(2)
    print("演示工作流开始")
    sample_csv = os.path.join(DATA_DIR, "input.csv")
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(sample_csv, "w", encoding="utf-8") as f:
        f.write("category,amount,some_feature\nA,10,1\nB,20,2\nA,5,3\n")
    print(f"已写入示例 CSV: {sample_csv}")
    await asyncio.sleep(10)

async def main():
    start_servers()
    try:
        await demo_workflow()
        print("演示完成，orchestrator 保持运行")
        while True:
            tail_output()
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("收到中断，准备退出...")
    finally:
        stop_servers()

if __name__ == '__main__':
    asyncio.run(main())
