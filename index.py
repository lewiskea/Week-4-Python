def file_read_write():
    # Step 1: Ask the user for the filename
    filename = input("Enter the name of the file to read: ")

    try:
        # Step 2: Open and read the file
        with open(filename, "r") as file:
            content = file.read()

        # Step 3: Modify the content (example: uppercase)
        modified_content = content.upper()

        # Step 4: Create a new filename for the modified file
        new_filename = "modified_" + filename

        # Step 5: Write the modified content into the new file
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"✅ File successfully modified and saved as '{new_filename}'.")

    except FileNotFoundError:
        print("❌ Error: The file you entered does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the program
if __name__ == "__main__":
    file_read_write()
