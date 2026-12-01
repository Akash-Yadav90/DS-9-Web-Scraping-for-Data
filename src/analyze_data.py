import pandas as pd
import matplotlib.pyplot as plt
import os

print("Starting Data Analysis...")

# Load dataset
df = pd.read_csv("data/books_data.csv")

print("\n========== BOOK DATA ANALYSIS ==========")

print("Total Books:", len(df))
print("Average Price:", round(df["price"].mean(), 2))
print("Maximum Price:", df["price"].max())
print("Minimum Price:", df["price"].min())

print("\nRating Distribution:")
print(df["rating"].value_counts())

print("\nAvailability Distribution:")
print(df["availability"].value_counts())

# Create screenshots folder
os.makedirs("screenshots", exist_ok=True)

# Chart 1: Rating Distribution
df["rating"].value_counts().plot(kind="bar")
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("screenshots/rating_distribution.png")
plt.show()
plt.close()

# Chart 2: Price Distribution
df["price"].plot(kind="hist", bins=20)
plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("screenshots/price_distribution.png")
plt.show()
plt.close()

# Chart 3: Availability Distribution
df["availability"].value_counts().plot(kind="bar")
plt.title("Book Availability Distribution")
plt.xlabel("Availability")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("screenshots/availability_distribution.png")
plt.show()
plt.close()

print("\nAnalysis completed successfully!")
print("Three charts saved inside screenshots folder.")