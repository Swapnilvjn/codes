"""Illustrates vectorized vs looped operations and timing.
Useful to discuss optimization and complexity trade-offs.
"""
import time
import numpy as np


def loop_scale(X, mean, std):
    out = np.empty_like(X)
    for i in range(X.shape[0]):
        for j in range(X.shape[1]):
            out[i, j] = (X[i, j] - mean[j]) / (std[j] + 1e-8)
    return out


def vectorized_scale(X, mean, std):
    return (X - mean) / (std + 1e-8)


def bench():
    X = np.random.randn(1000, 200)
    mean = X.mean(axis=0)
    std = X.std(axis=0)

    t0 = time.time()
    _ = loop_scale(X, mean, std)
    t_loop = time.time() - t0

    t0 = time.time()
    _ = vectorized_scale(X, mean, std)
    t_vec = time.time() - t0

    print(f'Loop time: {t_loop:.3f}s, Vectorized time: {t_vec:.3f}s')


if __name__ == '__main__':
    bench()
