"""Smart Budget Planner: 0/1 Knapsack with Dynamic Programming.

Type a budget, then add products (name, price, value).
The program picks the products with the highest total value
that still fit inside the budget. Each product is taken at most once.
"""


def read_number(prompt, minimum):
    """Read a whole number, ask again until it is valid."""
    while True:
        text = input(prompt).strip()
        if not text:
            print("  Please type a number.")
            continue
        try:
            number = int(text)
        except ValueError:
            print("  That is not a whole number. Try again.")
            continue
        if number < minimum:
            print("  The number must be %d or more." % minimum)
            continue
        return number


def read_products():
    """Read product lines until the user types an empty line."""
    products = []
    print("")
    print("Add products one per line as: name, price, value")
    print("Example: Headphones, 300, 50   (value = how much you want it)")
    print("Press Enter on an empty line when you are done.")
    while True:
        line = input("Product %d: " % (len(products) + 1)).strip()
        if line == "":
            break
        parts = [p.strip() for p in line.split(",")]
        if len(parts) != 3:
            print("  Use exactly: name, price, value")
            continue
        name = parts[0]
        if name == "":
            print("  The name cannot be empty.")
            continue
        try:
            price = int(parts[1])
            value = int(parts[2])
        except ValueError:
            print("  Price and value must be whole numbers.")
            continue
        if price < 1:
            print("  Price must be 1 or more.")
            continue
        if value < 0:
            print("  Value cannot be negative.")
            continue
        products.append((name, price, value))
    return products


def solve(products, budget):
    """Fill the DP table. table[i][b] = best value for first i items, budget b."""
    n = len(products)
    table = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, price, value = products[i - 1]
        for b in range(budget + 1):
            # Choice 1: leave this product out.
            table[i][b] = table[i - 1][b]
            # Choice 2: take it, if it fits, and keep it if it is better.
            if price <= b:
                with_item = table[i - 1][b - price] + value
                if with_item > table[i][b]:
                    table[i][b] = with_item

    # Walk back from the last cell to see which products were taken.
    chosen = []
    b = budget
    for i in range(n, 0, -1):
        if table[i][b] != table[i - 1][b]:
            chosen.append(products[i - 1])
            b -= products[i - 1][1]
    chosen.reverse()
    return table, chosen


def print_table(products, budget, table):
    """Print the whole DP table so it can be studied by hand."""
    print("")
    print("DP table (rows = products added so far, columns = budget):")
    print("        " + "".join("%5d" % b for b in range(budget + 1)))
    for i in range(len(products) + 1):
        label = "none".ljust(8) if i == 0 else products[i - 1][0][:8].ljust(8)
        print(label + "".join("%5d" % table[i][b] for b in range(budget + 1)))


def main():
    print("=" * 50)
    print(" Smart Budget Planner (0/1 Knapsack)")
    print("=" * 50)
    budget = read_number("Your budget: ", 1)
    products = read_products()

    if not products:
        print("")
        print("No products entered. Nothing to plan.")
        return

    # The table needs one cell per product per budget unit, so cap it.
    if len(products) * (budget + 1) > 5000000:
        print("")
        print("That budget is too large for the table. Try a smaller one.")
        return

    table, chosen = solve(products, budget)
    best_value = table[len(products)][budget]
    total_cost = sum(p[1] for p in chosen)

    print("")
    print("-" * 50)
    if not chosen:
        print("Nothing fits in this budget.")
        print("The cheapest product costs %d." % min(p[1] for p in products))
        print("Total cost: 0 of %d   Total value: 0" % budget)
        print("-" * 50)
        return

    print("Best combination:")
    for name, price, value in chosen:
        print("  - %-16s price %6d   value %6d" % (name, price, value))
    print("")
    print("Total cost:  %d of %d" % (total_cost, budget))
    print("Total value: %d" % best_value)
    print("Money left:  %d" % (budget - total_cost))
    print("-" * 50)

    if len(products) <= 8 and budget <= 30:
        answer = input("Show the DP table to study it? (y/n): ").strip().lower()
        if answer == "y":
            print_table(products, budget, table)


if __name__ == "__main__":
    main()
