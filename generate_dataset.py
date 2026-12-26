
import os
import random

random.seed(42)

folder = "datasets"
os.makedirs(folder, exist_ok=True)

topics = [
    "Big Data Hadoop",
    "MapReduce processing",
    "Cloud Computing",
    "Data Science",
    "Artificial Intelligence",
    "Distributed Systems"
]

sentences = [
    "processes large amounts of information",
    "supports data analysis",
    "uses mapper and reducer",
    "provides distributed storage",
    "improves processing performance",
    "helps in big data analytics"
]

with open("datasets/bigdata.txt", "w") as file:
    for i in range(50000):
        topic = random.choice(topics)
        sentence = random.choice(sentences)
        file.write(topic + " " + sentence + "\n")

print("50000 records created successfully")
