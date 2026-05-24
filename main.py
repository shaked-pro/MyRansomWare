import json
import hashlib
import os
import base64

targetPath=input("enter the path of the target folder to encrypt ")
fileCounter=1

for file in os.listdir(targetPath):
    name=file
    encryptedName=hashlib.sha256(file.encode('utf-8')).hexdigest()

    pathWithFile = targetPath+"\\"+name
    
    fileContent= open(pathWithFile, "rb") #reading as binary so every file can be encrypted
    content = fileContent.read() #already bytes as I have read the file as bianary
    encryptedContent =base64.b64encode(content).decode('utf-8')
    data = {"filehash":encryptedName , "fileContent": encryptedContent }
    with open(f"./jsonFiles/data{fileCounter}.json", "w") as file:
        json.dump(data, file, indent=4) 
    fileCounter+=1