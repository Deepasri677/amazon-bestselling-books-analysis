

import pandas as pd
import matplotlib.pyplot as plt

# Load actual Amazon dataset
url = "https://raw.githubusercontent.com/aiplanethub/Datasets/master/Amazon%20Top%2050%20Bestselling%20Books%202009%20-%202019.csv"

df = pd.read_csv(url)

print("Dataset Loaded Successfully!")
print("Total Books:", len(df))

# 1. Top 10 highest-rated books
print("\nTOP 10 HIGHEST RATED BOOKS")

top_rated = df.sort_values(
    "User Rating", ascending=False
).head(10)

print(top_rated[["Name", "Author", "User Rating"]])

top_rated.plot(
    x="Name", y="User Rating", kind="bar", legend=False
)
plt.title("Top 10 Highest Rated Books")
plt.tight_layout()
plt.savefig("top_rated_books.png")
plt.show()

# 2. Top 10 authors
print("\nTOP 10 AUTHORS")

top_authors = df["Author"].value_counts().head(10)

print(top_authors)

top_authors.plot(kind="bar")
plt.title("Top 10 Authors")
plt.xlabel("Author")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("top_authors.png")
plt.show()

# 3. Genre distribution
print("\nGENRE DISTRIBUTION")

genre_count = df["Genre"].value_counts()

print(genre_count)

genre_count.plot(kind="pie", autopct="%1.1f%%")
plt.title("Fiction vs Non-Fiction")
plt.ylabel("")
plt.tight_layout()
plt.savefig("genre_distribution.png")
plt.show()

# 4. Year-wise analysis
print("\nYEAR-WISE BOOK COUNT")

year_count = df.groupby("Year")["Name"].count()

print(year_count)

year_count.plot(kind="line", marker="o")
plt.title("Year-wise Bestseller Books")
plt.xlabel("Year")
plt.ylabel("Number of Books")
plt.grid(True)
plt.tight_layout()
plt.savefig("year_analysis.png")
plt.show()

# Save dataset
df.to_csv("amazon_books_analyzed.csv", index=False)

print("\nPROJECT COMPLETED SUCCESSFULLY!")
