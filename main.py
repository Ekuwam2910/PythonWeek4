# This program reads a file specified by the user, handles errors if file not found or unreadable, converts its content to uppercase, and writes the modified content to a new file.

def main():
    try:
        input_filename = input("Enter the filename to read: ")
        with open(input_filename, 'r') as file:
            content = file.read()
        modified_content = content.upper()
        output_filename = "modified_" + input_filename
        with open(output_filename, 'w') as file:
            file.write(modified_content)
        print(f"Modified content written to '{output_filename}'")
    except FileNotFoundError:
        print("Error: The file does not exist. Please check the filename and try again.")
    except IOError:
        print("Error: The file could not be read or written.")

if __name__ == "__main__":
    main()
