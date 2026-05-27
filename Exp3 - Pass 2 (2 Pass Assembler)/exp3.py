# Read files
with open("intermediate_code.txt") as f:
    ic = [line.split() for line in f if line.strip()]

with open("symbol_table.txt") as f:
    SYMTAB = [line.split() for line in f]

with open("literal_table.txt") as f:
    LITTAB = [line.split() for line in f]

print("Pass 2 Output\n")

mc = []

for record in ic:

    if not record or not record[1].startswith("("):
        continue

    stmt = record[1].strip("()").split(",")

    addr = ""

    if len(record) > 3:

        op = record[3].strip("()").split(",")

        if op[0] == "S":
            addr = SYMTAB[int(op[1]) - 1][-1]

        elif op[0] == "L":
            addr = LITTAB[int(op[1]) - 1][-1]

        else:
            addr = record[3]

    mc.append([
        record[0] + "+",
        stmt[1] if stmt[0] == "IS" else "",
        record[2] if len(record) > 2 else "",
        addr
    ])

# Print Machine Code
for line in mc:
    print(line)

# Save output
with open("machinecode.txt", "w") as f:
    for line in mc:
        f.write(" ".join(line) + "\n")

print("\nMachine code generated successfully.")