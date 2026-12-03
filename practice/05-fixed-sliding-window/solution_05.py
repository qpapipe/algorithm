def step_score(steps, k, lower, upper):
    total = 0
    for i in range(k):
        total += steps[i]

    score = 0
    if total < lower:
        score -= 1
    elif total > upper:
        score += 1

    for i in range(k, len(steps)):
        total += steps[i]
        total -= steps[i - k]

        if total < lower:
            score -= 1
        elif total > upper:
            score += 1

    return score


def decrypt(code, k):
    n = len(code)
    result = []

    if k == 0:
        return [0] * n

    total = 0

    if k > 0:
        for j in range(1, k + 1):
            total += code[j % n]

        for i in range(n):
            result.append(total)
            total -= code[(i + 1) % n]
            total += code[(i + k + 1) % n]
    else:
        count = -k
        for j in range(count, 0, -1):
            total += code[(-j) % n]

        for i in range(n):
            result.append(total)
            total -= code[(i - count) % n]
            total += code[i % n]

    return result
