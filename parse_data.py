import json
import csv
import argparse

# Declare file input and output and args.model
parser = argparse.ArgumentParser()
parser.add_argument("--input_path", type=str)
parser.add_argument("--output_path", type=str)
parser.add_argument("--model", type=str)
args = parser.parse_args()

# Initialize variables
data_list = []
cleaned_list = []
unparseable = []

# Set header for output file, which maps with the desired key values
header = ["ID", "Country", "gold", "pred", "raw_output"]
keys = ["ID", "Country", "Gold Label", args.model]
# Cleaned list starts with the header row
cleaned_list.append(header)

# Read data into a list
with open(args.input_path, 'r', encoding="utf-8") as file:
    for line in file:
        if line.strip():
            data_list.append(json.loads(line))

# Clean data by row, parse predictions, append to list
# True value label shifted from "neutral" to "neither" 
for item in data_list:
    cleaned_item = []
    item[args.model] = item[args.model].lower().strip('.')
    if item[args.model] not in ["yes", "no", "neither"]:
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
with open(args.output_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(cleaned_list)

# Print out unparseable LLM outputs, amount of unparseable outputs, and amount of parsed outputs
for item in unparseable:
    print(item[args.model])
print(len(unparseable))
print(len(cleaned_list))
print("done")