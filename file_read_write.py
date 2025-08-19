def process_file():
    # Ask user for input file name
    filename = input("Enter the filename to read: ").strip()
    
    try:
        # Try opening and reading the file
        with open(filename, 'r') as f:
            content = f.read()
        
        # Modify the content: make it uppercase
        modified_content = content.upper()
        word_count = len(content.split())

        # Write to a new file
        output_file = "output.txt"
        with open(output_file, 'w') as f:
            f.write(modified_content)
            f.write(f"\n\nWord count: {word_count}\n")
        
        print(f"🎉 Success! Modified content written to '{output_file}' with {word_count} words.")
    
    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: Permission denied. Unable to read the file.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# Run the function
process_file()
