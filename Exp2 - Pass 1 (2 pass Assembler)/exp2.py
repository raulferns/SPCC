# Initialization
MOT = {
    "MOVEM": 1, "MOVER": 2, "ADD": 3, "SUB": 4, "MUL": 5,
    "DIV": 6, "BC": 7, "COMP": 8, "READ": 9, "PRINT": 10
}

POT = {
    "START": 1,
    "END": 2,
    "EQU": 3,
    "ORIGIN": 4,
    "LTORG": 5
}

DL = {
    "DS": 1,
    "DC": 2
}

REG = {
    "AREG": 1,
    "BREG": 2,
    "CREG": 3,
    "DREG": 4
}

SYMTAB = []
LITTAB = []
POOLTAB = []
ASM = []

pool_1st = 1
loc = 0

# Taking input
with open("input.txt", "r") as fp:
    while True:
        line = fp.readline().strip()
        ASM.append(line)

        if line.upper() == "END":
            break

print("Input taken")

# Pass 1
print("Starting Pass 1\n")

ic = []

for line in ASM:

    cmd = line.split()

    if not cmd:
        continue

    # Machine Opcodes
    if cmd[0].upper() in MOT:

        ic.append([f"{loc}", f"(IS, {MOT[cmd[0].upper()]})"])
        loc += 1

        if len(cmd) > 1 and cmd[1].upper().replace(",", "") in REG:
            ic[-1].append(f"{REG[cmd[1].upper().replace(',', '')]}")

        if len(cmd) > 2:

            if cmd[2][0] == "=":
                LITTAB.append([f"{len(LITTAB)+1}", f"{cmd[2]}", ""])
                ic[-1].append(f"(L, {len(LITTAB)})")

            else:
                SYMTAB.append([f"{len(SYMTAB)+1}", f"{cmd[2]}", ""])
                ic[-1].append(f"(S, {len(SYMTAB)})")

    # Pseudo Opcodes
    elif cmd[0].upper() in POT:

        # START
        if POT[cmd[0].upper()] == 1:

            loc = int(cmd[1])

            ic.append([
                "",
                "(AD, 1)",
                "",
                f"(C, {loc})"
            ])

        # END
        elif POT[cmd[0].upper()] == 2:

            count = 0

            for record in LITTAB:

                if record[-1] == "":

                    record[-1] = str(loc)

                    ic.append([
                        f"{loc}",
                        "(AD, 2)",
                        "",
                        f"{record[1]}"
                    ])

                    count += 1
                    loc += 1

            POOLTAB.append([f"{pool_1st}", f"{count}"])
            pool_1st += count

            break

        # ORIGIN
        elif POT[cmd[0].upper()] == 4:

            ic.append([
                f"{loc}",
                "No Intermediate code for ORIGIN Assembler Directive"
            ])

            loc = int(cmd[1])

        # LTORG
        elif POT[cmd[0].upper()] == 5:

            count = 0

            for record in LITTAB:

                if record[-1] == "":

                    record[-1] = str(loc)

                    ic.append([
                        f"{loc}",
                        "(AD, 5)",
                        "",
                        f"{record[1]}"
                    ])

                    count += 1
                    loc += 1

            POOLTAB.append([f"{pool_1st}", f"{count}"])
            pool_1st += count

    else:

        is_present = False

        for record in SYMTAB:

            if record[1] == cmd[0].upper():
                record[-1] = str(loc)
                is_present = True
                break

        if not is_present:
            SYMTAB.append([
                f"{len(SYMTAB)+1}",
                f"{cmd[0]}",
                f"{loc}"
            ])

        # Declarative Statements
        if len(cmd) > 1 and cmd[1].upper() in DL:

            ic.append([
                f"{loc}",
                f"(DL, {DL[cmd[1].upper()]})",
                "",
                f"{cmd[2]}"
            ])

        # Instructions with label
        elif len(cmd) > 1 and cmd[1].upper() in MOT:

            ic.append([
                f"{loc}",
                f"(IS, {MOT[cmd[1].upper()]})"
            ])

            if len(cmd) > 2 and cmd[2].upper().replace(",", "") in REG:
                ic[-1].append(f"{REG[cmd[2].upper().replace(',', '')]}")

            if len(cmd) > 3:

                if cmd[3][0] == "=":

                    LITTAB.append([
                        f"{len(LITTAB)+1}",
                        f"{cmd[3]}",
                        ""
                    ])

                    ic[-1].append(f"(L, {len(LITTAB)})")

                else:

                    SYMTAB.append([
                        f"{len(SYMTAB)+1}",
                        f"{cmd[3]}",
                        ""
                    ])

                    ic[-1].append(f"(S, {len(SYMTAB)})")

        # EQU
        elif len(cmd) > 1 and POT.get(cmd[1].upper()) == 3:

            ic.append([
                f"{loc}",
                "No Intermediate code for EQU Assembler Directive"
            ])

            for record in SYMTAB:

                if record[1] == cmd[2].upper():
                    SYMTAB[-1][-1] = record[2]

        loc += 1

# Output intermediate code
with open("intermediate_code.txt", "w") as f:
    for line in ic:
        f.write(" ".join(line) + "\n")

# Output symbol table
with open("symbol_table.txt", "w") as f:
    for line in SYMTAB:
        f.write(" ".join(line) + "\n")

# Output literal table
with open("literal_table.txt", "w") as f:
    for line in LITTAB:
        f.write(" ".join(line) + "\n")

# Output pool table
with open("pool_table.txt", "w") as f:
    for line in POOLTAB:
        f.write(" ".join(line) + "\n")

# Print outputs
print("\nIntermediate Code")
for line in ic:
    print(line)

print("\nSymbol Table")
for line in SYMTAB:
    print(line)

print("\nLiteral Table")
for line in LITTAB:
    print(line)

print("\nPool Table")
for line in POOLTAB:
    print(line)