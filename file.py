# File Read & Write Challenge 🖋️: Create a program that reads a file and writes a modified version to a new file.
# Error Handling Lab 🧪: Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
def file():
    try:
        filename = input("Please enter the filename you want to read: ")
        with open(filename, 'r') as infile:
            content = infile.read()
        new_content = content.upper()
        new_filename = "a new " + filename
        with open(new_filename, 'w') as outfile:
            outfile.write(new_content)
        print(f"The modified content has been written to {new_filename}")

    except FileNotFoundError as e:
        print("The file  does not exist.")
    except IOError as e:
        print("The file you've entered cannot be read.")
    finally:
        print("Program run successfully.")

file()
