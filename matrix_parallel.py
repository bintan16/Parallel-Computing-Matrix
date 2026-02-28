from multiprocessing import Pool
import random
import time
import os

def compute_row(args):
    A, B, row_index = args
    N = len(A)
    row_result = []

    for j in range(N):
        sum_value = 0
        for k in range(N):
            sum_value += A[row_index][k] * B[k][j]
        row_result.append(sum_value)

    return (row_index, row_result)


if __name__ == "__main__":
    N = 500

    A = [[random.randint(1, 5) for _ in range(N)] for _ in range(N)]
    B = [[random.randint(1, 5) for _ in range(N)] for _ in range(N)]

    num_cores = os.cpu_count()
    print("Using", num_cores, "cores")

    start_time = time.time()

    with Pool(num_cores) as pool:
        results = pool.map(compute_row, [(A, B, i) for i in range(N)])

    C = [None] * N
    for row_index, row_result in results:
        C[row_index] = row_result

    end_time = time.time()

    parallel_time = end_time - start_time
    print("Execution Time (Parallel):", parallel_time)

    # =========================
    # SPEEDUP CALCULATION
    # =========================
    serial_time = 13.75835394859314   
    speedup = serial_time / parallel_time

    print("Speedup:", speedup)