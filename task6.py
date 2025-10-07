# Step 1: Write to the file
with open('output.txt', 'w') as f:
    text_to_write = input("Enter text to write to the file: ")
    f.write(text_to_write)
    print("Data successfully written to output.txt.")

# Step 2: Append to the file
with open('output.txt', 'a') as f:
    text_to_append = input("Enter additional text to append: ")
    f.write('\n' + text_to_append)
    print("Data successfully appended.")

# Step 3: Read and display the file content
with open('output.txt', 'r') as f:
    print("\nFinal content of output.txt:")
    print(f.read())
