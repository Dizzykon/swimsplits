# === Stage 20: Скользящее среднее ===
# Project: SwimSplits
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("window должен быть положительным")
    if not values:
        return []

    result = []
    queue = deque()
    running_sum = 0.0

    for index, value in enumerate(values):
        queue.append(value)
        running_sum += value
        if len(queue) > window:
            running_sum -= queue.popleft()
        if index >= window - 1:
            result.append(running_sum / window)

    return result


def splits_average(splits, window):
    times = [split.time for split in splits]
    return moving_average(times, window)


def pace_average(splits, window):
    paces = [split.pace for split in splits]
    return moving_average(paces, window)


def best_n(splits, n):
    paces = sorted((split.pace for split in splits), reverse=True)
    return paces[:n]


def moving_best(splits, window):
    if window <= 0:
        raise ValueError("window должен быть положительным")
    if not splits:
        return []

    result = []
    window_paces = deque()
    for split in splits:
        window_paces.append(split.pace)
        if len(window_paces) > window:
            window_paces.popleft()
        result.append(min(window_paces))

    return result
