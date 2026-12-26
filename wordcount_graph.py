
import matplotlib.pyplot as plt

words = []
counts = []

# Read Hadoop output
with open("output/part-r-00000", "r") as file:
    for line in file:
        parts = line.split()
        if len(parts) == 2:
            words.append(parts[0])
            counts.append(int(parts[1]))

# Display Hadoop output
print("\n======================================")
print("       HADOOP MAPREDUCE WORD COUNT")
print("======================================")
print("\nWORD             KEY-VALUE COUNT")
print("--------------------------------------")

for word, count in zip(words, counts):
    print(f"{word:15}  ({word}, {count})")

print("\nTotal Word Tokens:", sum(counts))
print("Unique Word Entries:", len(words))

# Create Matplotlib graph
plt.figure(figsize=(12, 6))
plt.bar(words, counts)

plt.xlabel("Words")
plt.ylabel("Frequency")
plt.title("Hadoop MapReduce - Word Count")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

# Save and display graph
plt.savefig("wordcount_graph.png")
print("\nGraph saved as wordcount_graph.png")
print("HADOOP MAPREDUCE: SUCCESS")

plt.show()

print("GRAPH DISPLAY COMPLETED")
