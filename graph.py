import matplotlib.pyplot as plt

words = []
counts = []

# Read Hadoop MapReduce output
with open("output/part-r-00000", "r") as file:
    for line in file:
        parts = line.strip().split()

        if len(parts) >= 2:
            try:
                words.append(parts[0])
                counts.append(int(parts[-1]))
            except ValueError:
                continue

# Select top 10 frequent words
data = sorted(zip(words, counts),
              key=lambda x: x[1],
              reverse=True)[:10]

top_words = [x[0] for x in data]
top_counts = [x[1] for x in data]

# Create colourful graph
plt.figure(figsize=(13, 7))

colors = [
    '#3498db', '#e74c3c', '#2ecc71',
    '#f39c12', '#9b59b6', '#1abc9c',
    '#e67e22', '#34495e', '#ff69b4', '#95a5a6'
]

bars = plt.bar(
    top_words,
    top_counts,
    color=colors[:len(top_words)],
    edgecolor='black',
    linewidth=0.7,
    width=0.65
)

# Add frequency values
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        str(int(height)),
        ha='center',
        va='bottom',
        fontsize=11,
        fontweight='bold'
    )

plt.title(
    "Hadoop MapReduce - Word Count Analysis",
    fontsize=17,
    fontweight='bold',
    pad=20
)

plt.xlabel("Words", fontsize=13, fontweight='bold')
plt.ylabel("Word Frequency", fontsize=13, fontweight='bold')

plt.xticks(rotation=35, ha='right', fontsize=11)
plt.yticks(fontsize=10)

plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.gca().set_axisbelow(True)

plt.tight_layout()

# Save high-quality graph
plt.savefig(
    "wordcount_graph.png",
    dpi=300,
    bbox_inches='tight'
)

print("====================================")
print(" HADOOP WORD COUNT GRAPH GENERATED ")
print("====================================")
print("Top 10 frequent words:")

for word, count in data:
    print(f"{word:15} : {count}")

print("Graph saved as wordcount_graph.png")

plt.show()
