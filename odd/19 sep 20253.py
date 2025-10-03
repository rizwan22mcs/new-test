# Open the file in read+write mode
with open("data.txt", mode="r") as file:
    # Write into the file
    file.readable("Hey there again\nIs thcis a new line?\n")

    # Move cursor back to start before reading
    file.seek(0)

    # Read the content
    read = file.read()

    print(read)
