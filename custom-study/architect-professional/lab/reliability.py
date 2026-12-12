"""Local toy exercise: parallel reads and retry after lost acknowledgement.
No network, credentials, or real side effects. Python 3.9+.
"""
from concurrent.futures import ThreadPoolExecutor
from time import sleep, perf_counter

def read(name):
    sleep(0.1)
    return name

def run_reads():
    tasks = ["logs", "config", "runbook"]
    start = perf_counter()
    sequential = [read(t) for t in tasks]
    elapsed_sequential = perf_counter() - start
    start = perf_counter()
    with ThreadPoolExecutor(max_workers=3) as pool:
        parallel = list(pool.map(read, tasks))
    elapsed_parallel = perf_counter() - start
    assert sequential == parallel
    print(f"sequential={elapsed_sequential:.3f}s parallel={elapsed_parallel:.3f}s")

def simulate(use_key):
    effects, saved = [], {}
    def operation(key):
        if use_key and key in saved:
            return saved[key]
        result = len(effects) + 1
        effects.append(result)
        saved[key] = result
        if result == 1:
            raise TimeoutError("committed, acknowledgement lost")
        return result
    try:
        operation("incident-001")
    except TimeoutError:
        operation("incident-001")
    return len(effects)

if __name__ == "__main__":
    run_reads()
    print("without dedup:", simulate(False))
    print("with dedup:", simulate(True))
    assert simulate(False) == 2
    assert simulate(True) == 1
    print("OK: toy assertions")
