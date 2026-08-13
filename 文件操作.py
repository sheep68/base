with open("./data.txt","r+",encoding= 'utf-8') as f:
    f.write("你好，李洋洋\n")
    print(f.read())