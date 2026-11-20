
import time
previous_fibonacci=dict()

def slow_fibo(n):
    if n == 0 or n == 1:
        return n
    return fibo(n-1) + fibo(n-2)

def fibo(n):
    if n == 0 or n == 1:
        return n
    # slow eager evaluation
    result = previous_fibonacci.get(n-1, fibo(n-1)) \
        + previous_fibonacci.get(n-2,fibo(n-2))
    previous_fibonacci[n] = result

    return result

n = 40

current_time = time.time_ns() / 10e6
print(fibo(n))
print(f"fibo duration: {time.time_ns() // 10e6 - current_time} ms")

current_time = time.time_ns() / 10e6
print(slow_fibo(n))
print(f"slow_fibo duration: {time.time_ns() // 10e6 - current_time} ms")



