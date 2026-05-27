def analyze_file(input_file, output_file):
    try:
        # Open and read the input file
        with open(input_file, "r") as file:
            content = file.read()

        # Initialize counters
        lines = content.count('\n') + 1
        blank_spaces = 0
        capital_letters = 0
        small_letters = 0

        # Analyze each character
        for char in content:
            if char == ' ':
                blank_spaces += 1
            elif 'A' <= char <= 'Z':
                capital_letters += 1
            elif 'a' <= char <= 'z':
                small_letters += 1

        # Write results to output file
        with open(output_file, "w") as out:
            out.write("File Analysis Result\n")
            out.write("\n")
            out.write(f"Number of lines : {lines}\n")
            out.write(f"Number of blank spaces : {blank_spaces}\n")
            out.write(f"Number of capital letters : {capital_letters}\n")
            out.write(f"Number of small letters : {small_letters}\n")

        print("Analysis completed successfully.")

    except FileNotFoundError:
        print("Input file not found. Please check the file name or path.")


# Function call
analyze_file("input.c", "output.txt")