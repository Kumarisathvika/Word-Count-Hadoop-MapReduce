
import random
from pathlib import Path

random.seed(42)

output_folder = Path("text_datasets/large_250k")
output_folder.mkdir(parents=True, exist_ok=True)

templates = [
    "Hadoop is a powerful framework for big data processing",
    "MapReduce processes large datasets using mapper and reducer",
    "Big data analytics helps organizations understand information",
    "Cloud computing provides scalable data storage and processing",
    "The mapper generates key value pairs for every word",
    "The reducer combines values and calculates word frequency",
    "Distributed computing processes data across multiple machines",
    "Hadoop supports reliable and scalable data processing",
    "Data analysis helps discover useful patterns in information",
    "Big data systems process large amounts of digital information"
]

for file_number in range(1, 6):
    file_path = output_folder / f"dataset{file_number}.txt"

    with open(file_path, "w", encoding="utf-8") as file:
        for record in range(50000):
            sentence = random.choice(templates)
            file.write(sentence + "\n")

    print(f"Created {file_path} with 50000 records")

print("\n========== DATASET GENERATION COMPLETED ==========")
print("Total files   : 5")
print("Records/file  : 50000")
print("Total records : 250000")
	
