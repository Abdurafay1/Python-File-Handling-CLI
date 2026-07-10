from pathlib import Path
import os 

def readfromfolders():
    path = Path('')
    items = list(path.rglob("*"))
    for i,item in enumerate(items,start=1):
        print(f"{i} : {item}")

def createfile():
    readfromfolders()
    try:
        name = input("enter file name you want to create :- ")
        p = Path(name)
        if not p.exists() :
            with open(p,'w') as fs:
                data = input("Enter data :- ")
                fs.write(data)
        else:
            print("file already exists ")        
    except Exception as err:
        print (f"an error occur {err}")
    else:
        print("successfully created ")    
def readfile():
    readfromfolders()
    try:
        name = input("enter file name you want to read :- ")
        p = Path(name)
        if  p.exists() and p.is_file() :
            with open(p) as fs:
                print(fs.read())
        else:
            print("file does not exists") 
            raise ValueError("give a valid file name for reading ")       
    except Exception as err:
        print (f"an error occur {err}")
    else:
        print("successfully read ")
def updatefile():
    readfromfolders()
    try:
        name = input("enter file name you want to update :- ")
        p = Path(name)
        if  p.exists() and p.is_file() :
            print("Press 1 for changing name of file ")
            print("Press 2 for overwriting data in file ")
            print("Press 3 for appending data in  file ")
            res = int(input("enter your response :- "))
            if res == 1:
                name2 = input("enter file name you want to rename :- ")
                p2 = Path(name2)
                p.rename(p2)
                print("successfully rename")
            elif res == 2:
                if  p.exists() and p.is_file() :
                    with open(p,'w') as fs:
                        data = input("Enter data :- ")
                        fs.write(data+"\n")
                        print("successfully overwrite")
                else:
                    print("file does not exists")     
                    raise ValueError("give a valid file")    
            elif res == 3:
                if  p.exists() and p.is_file() :
                    with open(p,'a') as fs:
                        data = input("Enter data :- ")
                        fs.write(data)
                        print("successfully append")
                else:
                    print("file does not exists")     
                    raise ValueError("give a valid file")          
        else:
            print("file does not exists") 
            raise ValueError("give a valid file")      
    except Exception as err:
        print (f"an error occur {err}")
    else:
        print("successfully updated ")
def deletefile():
    readfromfolders()
    try:
        name = input("enter file name you want to delete :- ")
        p = Path(name)
        if  p.exists() and p.is_file() :
            os.remove(p)
        else :
            print("File does not exists")
            raise ValueError("give a valid file")      
    except Exception as err:
        print (f"an error occur {err}") 
    else:
        print("successfully deleted ")
        
print("Press 1 for creating file ")
print("Press 2 for read from file ")
print("Press 3 for updating file ")
print("Press 4 for deleting file ")
c = int(input("enter what you do :- "))
if c == 1:
    createfile()
if c == 2:
    readfile()  
if c == 3:
    updatefile()
if c == 4:
    deletefile()    