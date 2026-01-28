# Task 1: Read a File and Handle Errors 

file_name = "sample.txt"

try:
    with open(file_name, "tr") as fh:
        print("Reading file content: ") 
        print(f"Line 1: {fh.readline()}")
        print(f"Line 2: {fh.readline()}")
except FileNotFoundError:
    print(f"Error! The file '{file_name}' was not found.")