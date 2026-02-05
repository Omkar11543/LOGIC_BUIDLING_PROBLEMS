with open("file.txt","w") as f:
    f.write("Beeeeeku\n")
    f.write("Baliuuuuuuu bakkiiii\n")
try: 
    with open("f.txt","r") as file:
        line=file.readlines()
        print(line)
except FileNotFoundError:
    print("File ledhu ga")