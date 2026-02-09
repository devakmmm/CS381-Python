"""
==============================================================================
CHAPTER 14: ASYNCIO AND CONCURRENCY INTRODUCTION
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Understand the difference between concurrency and parallelism
2. Use threading for I/O-bound tasks
3. Use asyncio for asynchronous programming
4. Write async functions with async/await
5. Understand the Global Interpreter Lock (GIL)
6. Choose the right concurrency model for your task

==============================================================================
THEORY NOTES: CONCURRENCY VS PARALLELISM
==============================================================================

CONCURRENCY: Managing multiple tasks that can make progress
             (not necessarily simultaneously)

PARALLELISM: Actually executing multiple tasks at the same time
             (requires multiple CPU cores)

ANALOGY:
- Concurrency: One chef switching between multiple dishes
- Parallelism: Multiple chefs cooking different dishes

PYTHON'S CONCURRENCY OPTIONS:

┌─────────────────┬────────────────────────────────────────────────────┐
│ Approach        │ Best For                                           │
├─────────────────┼────────────────────────────────────────────────────│
│ threading       │ I/O-bound tasks (file, network operations)         │
│ asyncio         │ High-volume I/O-bound tasks (many connections)     │
│ multiprocessing │ CPU-bound tasks (calculations, processing)         │
└─────────────────┴────────────────────────────────────────────────────┘

THE GLOBAL INTERPRETER LOCK (GIL):
- Python's GIL allows only one thread to execute Python bytecode at a time
- This means threading doesn't help for CPU-bound tasks
- Use multiprocessing for true parallelism

==============================================================================
THEORY NOTES: THREADING
==============================================================================

THREADING runs multiple threads in the same process.

BASIC USAGE:
    import threading
    
    def task(name):
        print(f"Task {name} starting")
        time.sleep(1)
        print(f"Task {name} done")
    
    threads = []
    for i in range(3):
        t = threading.Thread(target=task, args=(i,))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()  # Wait for all to complete

THREAD SAFETY:
- Shared data can cause race conditions
- Use locks: lock = threading.Lock(); with lock: ...

==============================================================================
THEORY NOTES: ASYNCIO
==============================================================================

ASYNCIO is Python's built-in async framework.

KEY CONCEPTS:
- Coroutine: async function (async def)
- await: Pause and wait for result
- Event loop: Manages coroutine execution

BASIC SYNTAX:
    import asyncio
    
    async def fetch_data():
        print("Fetching...")
        await asyncio.sleep(1)  # Simulates I/O
        return "data"
    
    async def main():
        result = await fetch_data()
        print(result)
    
    asyncio.run(main())

RUNNING MULTIPLE TASKS:
    async def main():
        tasks = [fetch_data() for _ in range(5)]
        results = await asyncio.gather(*tasks)
        print(results)

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

import threading
import time
import asyncio
from concurrent.futures import ThreadPoolExecutor


def example_sequential_vs_concurrent():
    """Shows difference between sequential and concurrent execution."""
    print("=== Sequential vs Concurrent ===\n")
    
    def slow_task(name, duration):
        """Simulates slow I/O operation."""
        print(f"  Task {name}: starting")
        time.sleep(duration)
        print(f"  Task {name}: done")
        return f"Result from {name}"
    
    # Sequential execution
    print("Sequential execution:")
    start = time.perf_counter()
    results = []
    for i in range(3):
        results.append(slow_task(f"S{i}", 1))
    seq_time = time.perf_counter() - start
    print(f"  Total time: {seq_time:.2f}s\n")
    
    # Concurrent with threading
    print("Concurrent execution (threading):")
    start = time.perf_counter()
    threads = []
    for i in range(3):
        t = threading.Thread(target=slow_task, args=(f"T{i}", 1))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
    thread_time = time.perf_counter() - start
    print(f"  Total time: {thread_time:.2f}s")
    print(f"  Speedup: {seq_time/thread_time:.1f}x")


def example_thread_pool():
    """Demonstrates ThreadPoolExecutor."""
    print("=== Thread Pool Executor ===\n")
    
    def process_item(item):
        """Simulate processing an item."""
        time.sleep(0.5)
        return item * 2
    
    items = list(range(10))
    
    # Sequential
    start = time.perf_counter()
    results_seq = [process_item(i) for i in items]
    seq_time = time.perf_counter() - start
    
    # Thread pool
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=5) as executor:
        results_pool = list(executor.map(process_item, items))
    pool_time = time.perf_counter() - start
    
    print(f"Processing {len(items)} items:")
    print(f"  Sequential: {seq_time:.2f}s")
    print(f"  Thread pool: {pool_time:.2f}s")
    print(f"  Speedup: {seq_time/pool_time:.1f}x")


async def example_async_basic():
    """Basic asyncio example."""
    print("=== Basic Asyncio ===\n")
    
    async def fetch_data(name, delay):
        """Simulates async I/O operation."""
        print(f"  {name}: starting fetch")
        await asyncio.sleep(delay)
        print(f"  {name}: done")
        return f"Data from {name}"
    
    # Sequential async (still waits for each)
    print("Sequential async:")
    start = time.perf_counter()
    
    r1 = await fetch_data("Task1", 1)
    r2 = await fetch_data("Task2", 1)
    r3 = await fetch_data("Task3", 1)
    
    seq_time = time.perf_counter() - start
    print(f"  Time: {seq_time:.2f}s\n")
    
    # Concurrent async (all at once)
    print("Concurrent async (gather):")
    start = time.perf_counter()
    
    results = await asyncio.gather(
        fetch_data("TaskA", 1),
        fetch_data("TaskB", 1),
        fetch_data("TaskC", 1)
    )
    
    conc_time = time.perf_counter() - start
    print(f"  Time: {conc_time:.2f}s")
    print(f"  Speedup: {seq_time/conc_time:.1f}x")


async def example_async_tasks():
    """Shows creating and managing async tasks."""
    print("=== Async Tasks ===\n")
    
    async def worker(name, queue):
        """Worker that processes items from queue."""
        while True:
            item = await queue.get()
            if item is None:  # Shutdown signal
                break
            print(f"  {name}: processing {item}")
            await asyncio.sleep(0.5)
            queue.task_done()
        print(f"  {name}: shutting down")
    
    # Create queue and workers
    queue = asyncio.Queue()
    
    # Add items to queue
    for i in range(6):
        await queue.put(f"item-{i}")
    
    # Create worker tasks
    workers = [
        asyncio.create_task(worker(f"Worker-{i}", queue))
        for i in range(2)
    ]
    
    # Wait for queue to be processed
    await queue.join()
    
    # Shutdown workers
    for _ in workers:
        await queue.put(None)
    
    await asyncio.gather(*workers)
    print("  All work completed!")


def example_thread_safety():
    """Demonstrates thread safety issues and locks."""
    print("=== Thread Safety ===\n")
    
    # Unsafe: race condition
    counter_unsafe = 0
    
    def increment_unsafe():
        nonlocal counter_unsafe
        for _ in range(100000):
            counter_unsafe += 1
    
    # Run without lock
    threads = [threading.Thread(target=increment_unsafe) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    print(f"Unsafe counter (expected 200000): {counter_unsafe}")
    
    # Safe: with lock
    counter_safe = 0
    lock = threading.Lock()
    
    def increment_safe():
        nonlocal counter_safe
        for _ in range(100000):
            with lock:
                counter_safe += 1
    
    threads = [threading.Thread(target=increment_safe) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    print(f"Safe counter (with lock):         {counter_safe}")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_download_simulator():
    """
    EASY - Problem 1: Download Simulator
    Use threading to simulate downloading 5 files concurrently.
    Each download takes 2 seconds.
    """
    pass


def practice_2_async_api_calls():
    """
    MEDIUM - Problem 2: Async API Calls
    Simulate making 10 API calls concurrently using asyncio.
    Each call takes 0.5-1.5 seconds (random).
    """
    pass


def practice_3_producer_consumer():
    """
    HARD - Problem 3: Producer-Consumer
    Implement a thread-safe producer-consumer pattern.
    Producer adds items, consumers process them.
    """
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    def download_file(file_id):
        print(f"  Downloading file {file_id}...")
        time.sleep(2)
        print(f"  File {file_id} complete")
    
    print("Downloading 5 files concurrently:")
    start = time.perf_counter()
    
    threads = []
    for i in range(5):
        t = threading.Thread(target=download_file, args=(i,))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
    
    elapsed = time.perf_counter() - start
    print(f"Total time: {elapsed:.2f}s (vs 10s sequential)")


async def solution_2():
    import random
    
    async def api_call(call_id):
        delay = random.uniform(0.5, 1.5)
        print(f"  API call {call_id}: starting ({delay:.1f}s)")
        await asyncio.sleep(delay)
        return f"Result {call_id}"
    
    print("Making 10 API calls concurrently:")
    start = time.perf_counter()
    
    tasks = [api_call(i) for i in range(10)]
    results = await asyncio.gather(*tasks)
    
    elapsed = time.perf_counter() - start
    print(f"  All calls completed in {elapsed:.2f}s")
    print(f"  Results: {len(results)} responses")


def solution_3():
    import queue
    
    def producer(q, items):
        for item in items:
            print(f"  Producing: {item}")
            q.put(item)
            time.sleep(0.1)
        # Signal end
        for _ in range(2):  # Number of consumers
            q.put(None)
    
    def consumer(q, name):
        while True:
            item = q.get()
            if item is None:
                break
            print(f"  {name} consuming: {item}")
            time.sleep(0.2)
        print(f"  {name} finished")
    
    q = queue.Queue()
    items = [f"item-{i}" for i in range(5)]
    
    # Start threads
    prod = threading.Thread(target=producer, args=(q, items))
    cons1 = threading.Thread(target=consumer, args=(q, "Consumer-1"))
    cons2 = threading.Thread(target=consumer, args=(q, "Consumer-2"))
    
    prod.start()
    cons1.start()
    cons2.start()
    
    prod.join()
    cons1.join()
    cons2.join()
    print("  All done!")


"""
==============================================================================
MINI-PROJECT: ASYNC WEB SCRAPER SIMULATOR
==============================================================================
"""

async def mini_project_scraper():
    """Simulate an async web scraper."""
    print("=" * 50)
    print("     ASYNC WEB SCRAPER SIMULATOR")
    print("=" * 50)
    
    import random
    
    async def fetch_page(url):
        """Simulate fetching a web page."""
        delay = random.uniform(0.5, 2.0)
        await asyncio.sleep(delay)
        return f"Content from {url} ({delay:.1f}s)"
    
    async def scrape_site(base_url, num_pages):
        """Scrape multiple pages from a site."""
        urls = [f"{base_url}/page{i}" for i in range(num_pages)]
        
        print(f"\nScraping {num_pages} pages from {base_url}")
        start = time.perf_counter()
        
        # Fetch all pages concurrently
        tasks = [fetch_page(url) for url in urls]
        results = await asyncio.gather(*tasks)
        
        elapsed = time.perf_counter() - start
        print(f"  Completed in {elapsed:.2f}s")
        return results
    
    # Simulate scraping
    await scrape_site("https://example.com", 10)
    print("\nScraping complete!")


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Concurrency Concepts:
- Concurrency: Managing multiple tasks
- Parallelism: Executing multiple tasks simultaneously
- GIL limits threading for CPU-bound tasks

Threading:
- Good for I/O-bound tasks
- Use Lock for shared data
- ThreadPoolExecutor for managing many threads

Asyncio:
- Async/await syntax for coroutines
- Single-threaded concurrency
- asyncio.gather() for concurrent execution
- Best for high-volume I/O

Choosing the Right Approach:
- I/O-bound (few tasks): threading
- I/O-bound (many tasks): asyncio
- CPU-bound: multiprocessing

==============================================================================
"""

def run_async_examples():
    """Run async examples."""
    print("Running async examples...\n")
    asyncio.run(example_async_basic())
    print()
    asyncio.run(example_async_tasks())


if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 14: ASYNCIO AND CONCURRENCY")
    print("=" * 70)
    print()
    
    example_sequential_vs_concurrent()
    print()
    
    example_thread_pool()
    print()
    
    example_thread_safety()
    print()
    
    run_async_examples()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1(), asyncio.run(solution_2()), solution_3()")
    print("Mini-project: asyncio.run(mini_project_scraper())")
    print("=" * 70)
