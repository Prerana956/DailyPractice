
# Writing data into a file
file = open("sample.txt", "w")
file.write("Python is easy to learn")
file.close()

# Reading data from file
file = open("sample.txt", "r")
data = file.read()
file.close()

# Counting words
words = data.split()

print("File Content:", data)
print("Total Words:", len(words))
