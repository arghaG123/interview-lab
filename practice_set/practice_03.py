
words = ['coding','IO','good']

with open("textfile.txt","r") as f:
    content = f.read()

for word in words:
    content = content.replace(word,"#" * len(word))

with open("textfile.txt","w") as f:
    f.write(content)