import time
from functools import wraps

def measure_time(func):
    @wraps(func)
    def wrapper(*args , **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        time_taken = end - start
        print(func.__name__,"took",round(time_taken,3)," seconds")
        return result
    return wrapper


@measure_time
def download_pdf():
    print("Downloading pdf ...")
    time.sleep(0.5)
    return "Download complete"

output = download_pdf()
print("Output :" ,output)
print("Function name kept safely :", download_pdf.__name__)