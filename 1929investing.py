import matplotlib.pyplot as plt

# -----------------------------
# Data from your chart
# -----------------------------
activities = [
    "Margin Buying\n(Speculative Leverage)",
    "Panic Selling\n& Liquidations",
    "Flight to Safety\n(Govt Bonds)",
    "Short Selling\n(Bearish Bets)",
    "Government Investment\n(New Deal)"
]

# Timeline positioning (earlier → later)
timeline_position = [1, 2, 3, 2.5, 4]

# Impact level (1 = low, 5 = extreme)
impact_level = [5, 5, 3, 4, 4]

# -----------------------------
# Chart 1: Timeline Chart
# -----------------------------
plt.figure()
plt.scatter(timeline_position, impact_level)
plt.plot(timeline_position, impact_level)

plt.xticks([1, 2, 3, 4],
           ["Pre-1929 Boom", "Crash (1929)", "Early Depression", "Recovery"])

plt.yticks([1, 2, 3, 4, 5],
           ["Very Low", "Low", "Moderate", "High", "Extreme"])

plt.xlabel("Economic Phase")
plt.ylabel("Market Impact Intensity")
plt.title("1929 Crash & Great Depression: Investing Activities Timeline")

for i, txt in enumerate(activities):
    plt.annotate(txt, (timeline_position[i], impact_level[i]))

plt.grid(True)
plt.show()

# -----------------------------
# Chart 2: Impact Comparison Bar Chart
# -----------------------------
plt.figure()
plt.barh(activities, impact_level)

plt.xlabel("Impact Intensity")
plt.title("Impact of Major Investing Activities (1929–1939)")

plt.xlim(0, 5)
plt.grid(True)
plt.show()
