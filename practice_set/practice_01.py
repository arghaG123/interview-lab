f = open("poem.txt")
content = f.read()
if("Twinkle" in content):
    print("Twinkle word is in this contents")
else:
    print("Twinkle work not in this content")
    
f.close()