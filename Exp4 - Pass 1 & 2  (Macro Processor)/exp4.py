# -------- PASS 1 & PASS 2 OF MACRO PROCESSOR --------

mnt = []
mdt = []
ala = []

expanded_code = []

# Read input file
with open("input.txt", "r") as f:
    lines = [line.strip() for line in f if line.strip()]

inside_macro = False
macro_name = ""
params = []

# ---------- PASS 1 ----------
for line in lines:

    if line == "MACRO":
        inside_macro = True
        continue

    if inside_macro:

        # Macro Header
        if not macro_name:

            parts = line.split()

            macro_name = parts[0]
            params = parts[1:]

            mnt.append([1, macro_name, 1])

            for i, p in enumerate(params):
                ala.append([f"#{i+1}", p])

            mdt.append(line)

        else:

            temp = line

            for i, p in enumerate(params):
                temp = temp.replace(p, f"#{i+1}")

            mdt.append(temp)

            if line == "MEND":
                inside_macro = False

# ---------- PASS 2 ----------
skip = False

for line in lines:

    if line == "MACRO":
        skip = True
        continue

    if skip:

        if line == "MEND":
            skip = False
            macro_name = ""
        continue

    # Macro Call
    if line.startswith("MULTIPLY"):

        parts = line.split()

        actual = parts[1:]

        for code in mdt[1:]:

            if code == "MEND":
                break

            temp = code

            for i, val in enumerate(actual):
                temp = temp.replace(f"#{i+1}", val)

            expanded_code.append(temp)

    else:
        expanded_code.append(line)

# ---------- OUTPUT ----------

print("\n========== PASS 1 OUTPUT ==========\n")

print("MNT (Macro Name Table)")
print("Index\tName\tMDT Index")

for row in mnt:
    print(f"{row[0]}\t{row[1]}\t{row[2]}")

print("\nMDT (Macro Definition Table)")
print("Index\tCode")

for i, row in enumerate(mdt, start=1):
    print(f"{i}\t{row}")

print("\nALA (Argument List Array)")
print("Index\tArgument")

for row in ala:
    print(f"{row[0]}\t{row[1]}")

print("\n========== PASS 2 OUTPUT ==========\n")

print("Expanded Code:\n")

for line in expanded_code:
    print(line)