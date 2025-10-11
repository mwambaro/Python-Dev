with open("pitch.txt", "r") as file:
    lines = file.readlines()
    number_of_lines = len(lines)
    number_of_words = sum(len(line.split()) for line in lines)
# It is safe to read the entire file and count characters to make sure 
# line feed characters are included
with open("pitch.txt", "r") as file:
    number_of_characters = len(file.read())
print(f"File stats:\n\tLines: {number_of_lines}\n\tWords: {number_of_words}\n\tCharacters: {number_of_characters}")