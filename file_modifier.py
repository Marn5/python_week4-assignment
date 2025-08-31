# File Read & Write Challenge with Line Numbers + Error Handling

filename = input("Enter the name of the file to read: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()  # read all lines

    # Add line numbers to each line
    modified_lines = [f"{i+1}: {line}" for i, line in enumerate(lines)]

    # Write the modified content to a new file
    new_filename = "numbered_" + filename
    with open(new_filename, "w") as new_file:
        new_file.writelines(modified_lines)

    print(f"Modified file with line numbers saved as '{new_filename}'!")

except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except PermissionError:
    print(f"Error: Permission denied to read '{filename}'.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
