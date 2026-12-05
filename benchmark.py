"""Run beside GameServer.py with: python benchmark.py"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import median
import subprocess
import sys
from threading import Event
from time import perf_counter, sleep
from xmlrpc.client import ServerProxy

URL = "http://127.0.0.1:8888"


def join(server, name):
    server.gameserver.AddPlayer(name, {"x": 0, "y": 100, "size": 40, "speed": 250})


def frame(server, name, x):
    start = perf_counter()
    server.gameserver.UpdateServerState(name, x, 100)
    server.gameserver.GetClientState()
    elapsed = perf_counter() - start
    sleep(max(0, 1 / 60 - elapsed))
    return elapsed * 1000


def measure(server, seconds):
    samples = []
    end = perf_counter() + seconds
    while perf_counter() < end or not samples:
        samples.append(frame(server, "A", len(samples) % 760))
    return samples


def second_client(stop, ready):
    with ServerProxy(URL) as server:
        join(server, "B")
        x = 0
        while not stop.is_set():
            frame(server, "B", x)
            ready.set()
            x = (x + 1) % 760


def benchmark(seconds):
    with ServerProxy(URL) as server:
        join(server, "A")
        alone = measure(server, seconds)
        stop, ready = Event(), Event()
        with ThreadPoolExecutor(max_workers=1) as pool:
            worker = pool.submit(second_client, stop, ready)
            try:
                while not ready.wait(0.1):
                    if worker.done():
                        worker.result()
                together = measure(server, seconds)
            finally:
                stop.set()
            worker.result()

    for label, samples in [("1 client", alone), ("2 clients", together)]:
        print(f"{label}: median {median(samples):.2f} ms ({len(samples)} frames)")
    print(f"Change: {median(together) - median(alone):+.2f} ms")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, default=30, help="seconds per phase")
    args = parser.parse_args()
    if args.seconds < 1:
        parser.error("--seconds must be at least 1")

    script = Path(__file__).with_name("GameServer.py")
    process = subprocess.Popen([sys.executable, "-u", script], stdout=subprocess.PIPE, text=True)
    try:
        # GameServer prints this after it has successfully opened port 8888.
        if not process.stdout.readline().startswith("Server starting"):
            raise SystemExit("Benchmark server could not start. Check the error above.")
        benchmark(args.seconds)
    finally:
        if process.poll() is None:
            process.terminate()
        process.wait()
        process.stdout.close()
