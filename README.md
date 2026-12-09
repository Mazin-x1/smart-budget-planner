# Smart Budget Planner (0/1 Knapsack)

A small console program for a Dynamic Programming course project. You type a budget and a list of products (name, price, value). The program picks the products with the highest total value that still fit inside the budget. Each product is taken at most once, which is the classic 0/1 knapsack problem, solved with a bottom-up DP table.

## Run it in the browser (nothing to install)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Mazin-x1/smart-budget-planner)

Click the badge above (or [this link](https://codespaces.new/Mazin-x1/smart-budget-planner)), wait for the terminal to appear, then type:

```bash
python budget_planner.py
```

The repo already has a devcontainer, so the container comes with Python ready.

## Run it on your own machine

Python 3.8 or newer, standard library only.

```bash
python budget_planner.py
```

## How to use it

1. Type your budget, for example `100`.
2. Add products one per line as `name, price, value`, for example `Headphones, 30, 50`.
3. Press Enter on an empty line when you are done.
4. The program prints the best combination, the total cost, the total value and the money left.

Bad input is not a crash: it says what is wrong and asks again. If nothing fits the budget, it says so and shows the cheapest price.

If there are 8 products or fewer and the budget is 30 or less, it offers to print the whole DP table so you can check it by hand.

## Example run

```text
Your budget: 100
Product 1: Headphones, 30, 50
Product 2: Mouse, 20, 30
Product 3: Keyboard, 50, 70
Product 4:

Best combination:
  - Headphones       price     30   value     50
  - Mouse            price     20   value     30
  - Keyboard         price     50   value     70

Total cost:  100 of 100
Total value: 150
Money left:  0
```

## How the algorithm works

- `table[i][b]` = the best total value you can get using the first `i` products with a budget of `b`.
- Base case: `table[0][b] = 0` for every `b`, because with no products the value is zero.
- For each product you take the better of two choices: leave it out (`table[i-1][b]`), or take it if it fits (`table[i-1][b - price] + value`).
- Walking back from `table[n][budget]` shows which products were actually chosen.

Time complexity `O(n * budget)`, space complexity `O(n * budget)`.

Course project: Dynamic Programming, 0/1 Knapsack.
