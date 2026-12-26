
import plotext as plt

words = []
counts = []

with open("output/part-r-00000") as file:
    for line in file:
        parts = line.split()
        if len(parts) == 2:
            words.append(parts[0])
            counts.append(int(parts[1]))

print("\n===== HADOOP MAPREDUCE OUTPUT =====\n")

for word, count in zip(words, counts):
    print(f"{word:15} {count}")

print("\n===== WORD COUNT BAR GRAPH =====\n")

plt.bar(words, counts)
plt.title("Hadoop Word Count")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.show()
