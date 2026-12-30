import asyncio
import httpx
import time

urls = ["https://httpbin.org/delay/1"] * 5

def fetch_syncronusly():
    start = time.perf_counter()
    with httpx.Client() as client:
        for url in urls:
            client.get(url)
    print(f"Sequential time : {time.perf_counter() - start:.2f} seconds")

async def fetch_concurrent():
        start = time.perf_counter()
        async  with httpx.AsyncClient() as client:
               await asyncio.gather(*(client.get(url) for url in urls))
        print(f"Concurrent time:{time.perf_counter() - start:.2f} seconds")

if __name__ == "__main__" :
    fetch_syncronusly()
    asyncio.run(fetch_concurrent())