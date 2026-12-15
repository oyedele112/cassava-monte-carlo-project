import random
import matplotlib.pyplot as plt


# Function 1: Generate a value from a triangular distribution
def triangular_from_u(u, low, mode, high):
    f = (mode - low) / (high - low)

    if u < f:
        value = low + ((u * (high - low) * (mode - low)) ** 0.5)
    else:
        value = high - (((1 - u) * (high - low) * (high - mode)) ** 0.5)

    return value


# Function 2: Calculate the profit from cassava farming
def profit(yield_tonnes, price):
    revenue = yield_tonnes * price
    variable_cost = yield_tonnes * 20
    total_cost = 500 + variable_cost

    result = revenue - total_cost

    return result


# Function 3: Calculate the probability of making a loss
def probability_of_loss(profits):
    losses = 0

    for amount in profits:
        if amount < 0:
            losses = losses + 1

    probability = losses / len(profits)

    return probability


# Function 4: Simulate the probability of loss
def simulate_loss_probability(n, seed, most_likely_price=80):
    rng = random.Random(seed)

    profits = []

    for i in range(n):
        yield_u = rng.random()
        price_u = rng.random()

        cassava_yield = triangular_from_u(yield_u, 8, 12, 16)
        selling_price = triangular_from_u(price_u, 60, most_likely_price, 110)

        result = profit(cassava_yield, selling_price)

        profits.append(result)

    probability = probability_of_loss(profits)

    return probability


# Function 5: Calculate standard error
def standard_error(p, n):
    error = (p * (1 - p) / n) ** 0.5

    return error


# Function 6: Calculate the 95% confidence interval
def confidence_interval(p, n):
    error = standard_error(p, n)

    lower_limit = p - (1.96 * error)
    upper_limit = p + (1.96 * error)

    return lower_limit, upper_limit


# MAIN PROGRAM

# Number of simulations and random seed
number_of_trials = 10000
seed = 42

rng = random.Random(seed)

all_profits = []

# Run 10,000 farming simulations
for i in range(number_of_trials):

    yield_u = rng.random()
    price_u = rng.random()

    cassava_yield = triangular_from_u(yield_u, 8, 12, 16)
    selling_price = triangular_from_u(price_u, 60, 80, 110)

    result = profit(cassava_yield, selling_price)

    all_profits.append(result)


# Calculate probability of loss
p = probability_of_loss(all_profits)

# Calculate standard error
se = standard_error(p, number_of_trials)

# Calculate confidence interval
lower, upper = confidence_interval(p, number_of_trials)


# Display results
print("CASSAVA FARMING MONTE CARLO SIMULATION")
print("--------------------------------------")

print("Number of simulations:", number_of_trials)
print("Random seed:", seed)

print("Probability of loss:", round(p, 4))
print("Probability of loss (%):", round(p * 100, 2), "%")

print("Standard Error:", round(se, 4))

print("95% Confidence Interval:")
print("Lower limit:", round(lower, 4))
print("Upper limit:", round(upper, 4))


# HISTOGRAM OF PROFITS

plt.figure(figsize=(10, 5))

plt.hist(all_profits, bins=40, edgecolor="black")

plt.axvline(0, color="red", linestyle="--", label="Break-even point")

plt.title("Distribution of Cassava Farming Profits")
plt.xlabel("Profit (Thousand Naira)")
plt.ylabel("Frequency")

plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.show()


# SENSITIVITY ANALYSIS

most_likely_prices = [65, 70, 75, 80, 85, 90, 95, 100]

loss_probabilities = []

for price in most_likely_prices:

    probability = simulate_loss_probability(
        10000,
        seed=42,
        most_likely_price=price
    )

    loss_probabilities.append(probability)

    print(
        "Most likely price:", price,
        "| Probability of loss:", round(probability * 100, 2), "%"
    )


# Plot sensitivity analysis

plt.figure(figsize=(10, 5))

plt.plot(
    most_likely_prices,
    [x * 100 for x in loss_probabilities],
    marker="o"
)

plt.title("Effect of Selling Price on Probability of Loss")
plt.xlabel("Most Likely Selling Price (Thousand Naira)")
plt.ylabel("Probability of Loss (%)")

plt.grid(True)

plt.show()
