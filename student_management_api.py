from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Students(BaseModel):
    id: int
    name: str
    age: int
    course: str
    
StudentList: List[Students] = []

# decorators
@app.post("/StudentList")
def addStu(studObj: Students):
    StudentList.append(studObj)
    return {"message":"Student added successfully."}


@app.get("/StudentList")
def presentList():
    return StudentList


@app.put("/StudentList/{studentID}")
def updateStud(studentID: int, studObj: Students):
    for index, stud in enumerate(StudentList):
        if stud.id == studentID:
            StudentList[index] = studObj
            return {"message":"Student updated successfully."}
    return {"error": "Student not found."}

@app.delete("/StudentList/{StudentId}")
def dlt(StudentId: int):
    for index, studObj in enumerate(StudentList):
        if studObj.id == StudentId:
            StudentList.pop(index)
            return {"message":"Student record deleted successfully."}
    return {"error":"Student not found."}


@app.get("/StudentList/{StudentId}")
def getStudent(StudentId: int):
    for index, studObj in enumerate(StudentList):
        if studObj.id == StudentId:
            return studObj
    return {"error": "Student not found"}