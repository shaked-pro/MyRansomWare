import os
import json
import base64

targetPath = input("Enter path of json folder: ")
fileCounter=1

for file in os.listdir(targetPath):
    if file.endswith(".json"):
        jsonPath = os.path.join(targetPath, file)
        with open(jsonPath, "r") as f:
            data = json.load(f)
        encodedContent = data["fileContent"]
        originalBytes = base64.b64decode(encodedContent)
        restoredPath = os.path.join(targetPath, f"restored_{fileCounter}")
        with open(restoredPath, "wb") as restoredFile:
            restoredFile.write(originalBytes)
        fileCounter+=1

print("Files restored successfully.")