from stats import average, highest, lowest, pass_count

with open(".env") as f:
    settings = dict(line.strip().split("=", 1) for line in f if line.strip())

MARKS = [54, 68, 70, 91, 87]

print("Marks Tool")
print("Count :", len(MARKS))
print("Average:", average(MARKS))
print("Highest:", highest(MARKS))
print("Lowest :", lowest(MARKS))

pass_mark = int(settings["PASS_MARK"])
print("Passed :", pass_count(MARKS, pass_mark), "of", len(MARKS))
