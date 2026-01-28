# Task 2: Write and Append Data to a File

file_name = "output.txt"

with open(file_name, "wt") as fh:
    text = input("Enter text to write to the file: ")
    fh.write(f'{text}\n')
    print(f"Data successfully written to {file_name}.")
    print()
    print()
    
with open(file_name, "at") as fh:
    text = input("Enter additional text to append: ")
    fh.write(f'{text}\n')
    print("Data successfully appended.")
    print()
    print()


with open(file_name, "rt") as fh:
    print(f"Final content of {file_name}:")
    content = fh.read()
    print(content)