file_read = open('roy8.txt', 'r')
print("File in read mode -")
print(file_read.read())
file_read.close()

file_write = open('roy8.txt', 'w')
file_write.write("Hi! I am Penguin. I like math")
file_write.close()

file_append = open('roy8', 'a')
file_append.write("\n File in append mode......")
file_append.write("My favorite subject is math.")
file_append.close()

file_read = open('roy8.txt', 'r')
print(file_read.read())
file_read.close()