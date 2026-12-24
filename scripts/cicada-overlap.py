import random

def main():
    years = 500
    # Brood cycles: 13-year and 17-year periodical cicadas, emerging every N years.
    # Start both broods in year 0, then count years when both emerge together.
    coinc = [y for y in range(years) if y % 13 == 0 and y % 17 == 0]
    print("years 0-499 with both broods out (start year 0):", coinc)
    print("count:", len(coinc))

    # Random starting offsets: which year each brood first emerged is arbitrary.
    random.seed(1)
    trials = 1000
    total = 0
    for _ in range(trials):
        a = random.randrange(13)
        b = random.randrange(17)
        total += sum(1 for y in range(years) if y % 13 == a and y % 17 == b)
    print("mean overlaps over", trials, "random offset pairs:", round(total / trials, 3))
    print("expected from theory (500/221):", round(500 / 221, 3))

main()
