from flask import Flask, request, jsonify
from flask_cors import CORS
from pathlib import Path

app = Flask(__name__)
CORS(app)
BASE = Path("user_files")
BASE.mkdir(exist_ok=True)

@app.route("/create", methods=["POST"])
def create():
    d = request.json
    p = BASE / d["name"]
    if p.exists(): return jsonify({"error": "File already exists"}), 400
    p.write_text(d.get("content", ""))
    return jsonify({"message": "File created successfully"})

@app.route("/read", methods=["POST"])
def read():
    p = BASE / request.json["name"]
    if not p.exists(): return jsonify({"error": "No such file"}), 404
    return jsonify({"content": p.read_text()})

@app.route("/update", methods=["POST"])
def update():
    d = request.json
    p = BASE / d["name"]
    if not p.exists(): return jsonify({"error": "No such file"}), 404
    if d["mode"] == "rename":
        np = BASE / d["newname"]
        if np.exists(): return jsonify({"error": "New name already exists"}), 400
        p.rename(np)
    elif d["mode"] == "append":
        p.write_text(p.read_text() + "\n" + d["content"])
    else:
        p.write_text(d["content"])
    return jsonify({"message": "Updated successfully"})

@app.route("/delete", methods=["POST"])
def delete():
    p = BASE / request.json["name"]
    if not p.exists(): return jsonify({"error": "No such file"}), 404
    p.unlink()
    return jsonify({"message": "File deleted successfully"})

app.run(debug=True, port=5000)


# from pathlib import Path
# import os 

# def createfile():
#     try:
#         name = input("please tell your file name :- ")
#         path = Path(name)
#         if not path.exists():
#             with open(path,"w") as fs:
#                 data = input("what you want to write:- ")
#                 fs.write(data)
#             print("file created successfully")
#         else:
#             print("Error File name already exists")
#     except Exception as err:
#         print(f"an error occured as {err}")

# def readfile():
#     try:
#         name = input("Please tell your file name :- ")
#         path = Path(name)
#         if path.exists():
#             with open(path,"r") as fs:
#                 content = fs.read()
#                 print(f"your file content is \n {content}")
#         else:
#             print("error no such file exists")
#     except Exception as err:
#         print(f"An error occured as {err}")

# def updatefile():
#     try:
#         name = input("please tell your file name :- ")
#         path = Path(name)

#         if path.exists():
#             print("operations ")
#             print("1 . Renaming the file ")
#             print("2 . Appending the content")
#             print("3 . Overwriting the file ")

#             choice = int(input("Enter your option :- "))

#             if choice == 1:
#                 newname = input("tell your new file name:- ")
#                 new_path = Path(newname)
#                 if not new_path.exists():
#                     path.rename(new_path)
#                     print("renamed successfully ")
#                 else:
#                     print("file already exists")
            
#             elif choice == 2:
#                 with open(path,'a') as fs:
#                     data = input("what do you want to append :- ")
#                     fs.write(" \n"+data)
#                 print("successfully appended")
            
#             elif choice == 3:
#                 with open(path , "w") as fs:
#                     data = input("what do you want to overwrite :- ")
#                     fs.write(" \n"+data)
#                 print("successfully overwrittten")

#     except Exception as err:
#         print(f"An error occured as {err}")




# def deletefile():
#     try:
#         name = input("please tell your file name :- ")
#         path = Path(name)
#         if path.exists():
#             path.unlink()
#             print("file deleted successfully")
#         else:
#             print("Error no such file exists")
#     except Exception as err:
#         print(f"An error occured as {err}")



# print("press 1 for creating a file")
# print("press 2 for reading a file")
# print("press 3 for updating a file")
# print("press 4 for deleting a file")

# a = int(input("\ntell your response :- "))


# if a == 1:
#     createfile()
# if a == 2:
#     readfile()
# if a == 3:
#     updatefile()
# if a == 4:
#     deletefile()