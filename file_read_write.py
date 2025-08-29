input_file = "sample_input.txt"
output_file = "modified_output.txt"

try:
    with open(input_file, "r") as f:
        content = f.readlines()

    modified_content = [line.upper() for line in content]

    with open(output_file, "w") as f:
        f.writelines(modified_content)

    print(f"Modified content written to '{output_file}' successfully!")

except FileNotFoundError:
    print(f"Error: The file '{input_file}' does not exist.")
except Exception as e:
    print(f"An error occurred: {e}")
