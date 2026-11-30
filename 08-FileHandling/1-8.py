def read_from_file(name):
   with open(name) as file:
      content = file.read()
   return content

file_content = read_from_file("pets.txt")
file_lines = file_content.splitlines()

for line in file_lines:
   split_line = line.split()
   print(len(split_line), line)