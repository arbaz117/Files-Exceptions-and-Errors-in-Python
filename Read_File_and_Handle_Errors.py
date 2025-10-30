import os  # Import the 'os' module for operating system related functionalities

# Define the name of the file we want to work with
file_name = "sample.txt"

# Check if the file exists at the specified path
if os.path.exists(file_name):
    # If the file exists, proceed to open and read it
    # 'with open(...) as file:' ensures the file is properly closed after its block finishes
    with open(file_name, "r") as file:
        # Iterate over each line in the file
        for line in file:
            # Print the line, removing leading/trailing whitespace (including newline characters)
            print(line.strip())
else:
    # If the file does not exist, print an error message
    print(f"Error: The file '{file_name}' was not found.")
    print("Please check the file path and try again.")