def report(scores):
    if not scores:
        return 0
    return sum(scores) / len(scores)
print(report([80, 90, 100]))
