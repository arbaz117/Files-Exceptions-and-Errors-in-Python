# 1. Take user input and write it to a file named output.txt

# Get input from the user
user_input_initial = input("Enter some text to write to the file: ")

# Open the file in write mode ('w'). If the file doesn't exist, it will be created.
# If it exists, its content will be truncated (emptied) before writing.
with open("output.txt", "w") as file:
    file.write(user_input_initial + "\n") # Add a newline character for readability


# 2. Append additional data to the same file

# Get more input to append
user_input_append = input("Enter more text to append to the file: ")

# Open the file in append mode ('a'). This will add new content to the end
# of the file without deleting existing content.
with open("output.txt", "a") as file:
    file.write(user_input_append + "\n") # Add a newline character


# 3. Read and display the final content of the file

print("\n--- Final content of output.txt ---")

# Open the file in read mode ('r') to display its content
with open("output.txt", "r") as file:
    # Read all lines from the file and print them
    for line in file:
        print(line.strip()) # .strip() removes potential leading/trailing whitespace including newlines
print("-----------------------------------\n")
