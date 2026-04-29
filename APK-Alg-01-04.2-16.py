import random

def simulate():
    results = []
    while True:
        flip = random.choice(['A', 'O'])
        results.append(flip)
        if len(results) >= 3 and (results[-3:] == ['A', 'A', 'A'] or results[-3:] == ['O', 'O', 'O']):
            break
    print(' '.join(results), f"({len(results)} sorteios)")
    return len(results)

totals = []
for _ in range(10):
    totals.append(simulate())

average = sum(totals) / len(totals)
print(f"Na média, foram necessários {average:.1f} sorteios.")