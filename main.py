# Courier Package Log Example

import array

# ---------------- Integers ----------------
# Example: number of packages delivered per day
quantities = [12, 15, 9, 20, 18]

total = sum(quantities)
average = total / len(quantities)
minimum = min(quantities)
maximum = max(quantities)

print("---- Integers ----")
print(f"Total packages: {total}")
print(f"Average per day: {average:.2f}")
print(f"Minimum: {minimum}, Maximum: {maximum}\n")

# ---------------- Strings ----------------
report = f"Courier Package Log Report: Total={total}, Average={average:.2f}"
summary = f"Min={minimum}, Max={maximum}, Days={len(quantities)}"
print("---- Strings ----")
print(report)
print(summary + "\n")

# ---------------- Booleans ----------------
threshold = 14
if average > threshold and maximum > 15:  # compound condition
    status = "Above Standard"
else:
    status = "Below Standard"

print("---- Booleans ----")
print(f"Status based on threshold {threshold}: {status}\n")

# ---------------- Lists ----------------
items = ["Box A", "Box B", "Box C", "Box D"]
print("---- Lists ----")
print("Original items:", items)

# Add new element
items.append("Box E")

# Remove one based on condition (remove any item starting with 'C')
items = [i for i in items if not i.startswith("Box C")]

# Sort list
items.sort()
print("Modified items:", items, "\n")

# ---------------- Arrays ----------------
arr = array.array('i', [12, 15, 9, 20, 18])  
arr_sum = sum(arr)

print("---- Arrays ----")
print("Array sum:", arr_sum)
print("List sum :", total)
print("Are they equal?", arr_sum == total, "\n")

# ---------------- Dictionaries ----------------
records = [
    {"id": 1, "name": "Package A", "value": 100},
    {"id": 2, "name": "Package B", "value": 200},
    {"id": 3, "name": "Package C", "value": 150},
]

print("---- Dictionaries ----")
print("Original records:", records)

# Update one record
records[1]["value"] = 250  # update Package B

# Delete another
records = [r for r in records if r["id"] != 3]  # remove Package C

# Compute total value
total_value = sum(r["value"] for r in records)

print("Modified records:", records)
print(f"Total value across records: {total_value}")
