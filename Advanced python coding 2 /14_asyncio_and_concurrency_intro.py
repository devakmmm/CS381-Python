"""
Chapter 14: asyncio and Concurrency (Intro)

Learning Objectives
- Understand concurrency vs parallelism.
- Use asyncio for cooperative multitasking.
- Use threading for I/O-bound tasks.
- Use multiprocessing for CPU-bound tasks (conceptual).

Theory Notes
- Concurrency is about dealing with many tasks at once; parallelism is doing many tasks at the same time.
- asyncio uses an event loop and await to pause/resume tasks.
- Threads share memory; processes have separate memory.

Worked Examples
Example 1: asyncio sleep tasks
# Sample output:
# Task A done
# Task B done

Common Mistakes + Debugging Tips
- Forgetting to await async functions.
- Using threads for CPU-bound tasks (may not help due to GIL).

Mini-Project: Async Timer
Specs
- Schedule three timers with different delays.
- Print when each finishes.
Solution included below.
"""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from typing import List


async def async_task(name: str, delay: float) -> None:
    await asyncio.sleep(delay)
    print(f"Task {name} done")


def blocking_io_task(n: int) -> int:
    total = 0
    for i in range(n):
        total += i
    return total


def run_thread_pool() -> None:
    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(blocking_io_task, 100000) for _ in range(2)]
        results = [f.result() for f in futures]
    print(results)


def mini_project_async_timer() -> None:
    async def runner() -> None:
        await asyncio.gather(
            async_task("A", 1.0),
            async_task("B", 0.5),
            async_task("C", 0.2),
        )

    asyncio.run(runner())


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Explain concurrency vs parallelism (comment).
# 2) [Easy] Create an async function that waits 0.1s then prints.
# 3) [Easy] Use asyncio.run to execute it.
# 4) [Medium] Use asyncio.gather to run two tasks.
# 5) [Medium] Use ThreadPoolExecutor to run two functions.
# 6) [Medium] Explain why asyncio is good for I/O-bound tasks.
# 7) [Hard] Create a producer/consumer async queue.
# 8) [Hard] Compare threading and multiprocessing (comment).
# 9) [Hard] Build a simple rate-limited async loop.
# 10) [Hard] Measure time saved by running tasks concurrently.


# Solutions

def solution_p1() -> None:
    # Concurrency: managing multiple tasks; parallelism: executing tasks at the same time.
    print("Concurrency manages many tasks; parallelism runs tasks simultaneously.")


def solution_p2() -> None:
    async def say() -> None:
        await asyncio.sleep(0.1)
        print("done")

    asyncio.run(say())


def solution_p3() -> None:
    async def hello() -> None:
        print("hi")

    asyncio.run(hello())


def solution_p4() -> None:
    async def task(name: str) -> None:
        await asyncio.sleep(0.1)
        print(name)

    async def main() -> None:
        await asyncio.gather(task("A"), task("B"))

    asyncio.run(main())


def solution_p5() -> None:
    with ThreadPoolExecutor(max_workers=2) as ex:
        futures = [ex.submit(blocking_io_task, 10000), ex.submit(blocking_io_task, 10000)]
        print([f.result() for f in futures])


def solution_p6() -> None:
    # asyncio is good for I/O-bound tasks because tasks can yield while waiting.
    print("asyncio fits I/O-bound work where tasks wait and can yield.")


def solution_p7() -> None:
    async def producer(q: asyncio.Queue[int]) -> None:
        for i in range(3):
            await q.put(i)
        await q.put(-1)

    async def consumer(q: asyncio.Queue[int]) -> None:
        while True:
            item = await q.get()
            if item == -1:
                break
            print(item)

    async def main() -> None:
        q: asyncio.Queue[int] = asyncio.Queue()
        await asyncio.gather(producer(q), consumer(q))

    asyncio.run(main())


def solution_p8() -> None:
    # Threads share memory; processes have separate memory and avoid the GIL for CPU-bound work.
    print("Threads share memory; processes separate memory and can run in parallel.")


def solution_p9() -> None:
    async def rate_limited() -> None:
        for i in range(3):
            print(i)
            await asyncio.sleep(0.5)

    asyncio.run(rate_limited())


def solution_p10() -> None:
    async def task(delay: float) -> None:
        await asyncio.sleep(delay)

    async def main() -> None:
        await asyncio.gather(task(0.5), task(0.5))

    asyncio.run(main())


def run_demos() -> None:
    mini_project_async_timer()


if __name__ == "__main__":
    run_demos()
