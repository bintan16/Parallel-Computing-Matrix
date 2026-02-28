import random
import time

def matrix_multiply(A, B):
    N = len(A)
    C = [[0]*N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            for k in range(N):
                C[i][j] += A[i][k] * B[k][j]

    return C


if __name__ == "__main__":
    N = 500

    A = [[random.randint(1, 5) for _ in range(N)] for _ in range(N)]
    B = [[random.randint(1, 5) for _ in range(N)] for _ in range(N)]

    start = time.time()
    C = matrix_multiply(A, B)
    end = time.time()

    print("Execution Time (Serial):", end - start)