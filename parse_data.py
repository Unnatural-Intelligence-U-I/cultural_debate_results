import json
import csv

# Declare file input and output and model
file_input = "output_aya_norot.txt"
file_output = "output_aya_norot.csv"
# Model can be "aya" or "seallm" as they map to keys in the input file
model = "aya"

# Initialize variables
data_list = []
cleaned_list = []
unparseable = []

# Set header for output file, which maps with the desired key values
header = ["ID", "Country", "gold", "pred", "raw_output"]
keys = ["ID", "Country", "Gold Label", model]
# Cleaned list starts with the header row
cleaned_list.append(header)

# Read data into a list
with open(file_input, 'r', encoding="utf-8") as file:
    for line in file:
        if line.strip():
            data_list.append(json.loads(line))

# Clean data by row, parse predictions, append to list
# True value label shifted from "neutral" to "neither" 
for item in data_list:
    cleaned_item = []
    item[model] = item[model].lower().strip('.')
    if item[model] not in ["yes", "no", "neither"]:
        unparseable.append(item)
    else:
        for key in keys:
            if key == "Gold Label" and item[key] == "neutral":
                cleaned_item.append("neither")
            else:
                cleaned_item.append(item[key])
        cleaned_item.append(item)
        cleaned_list.append(cleaned_item)

# Write cleaned data to output file
with open(file_output, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(cleaned_list)

# Print out unparseable LLM outputs, amount of unparseable outputs, and amount of parsed outputs
for item in unparseable:
    print(item[model])
print(len(unparseable))
print(len(cleaned_list))
print("done")