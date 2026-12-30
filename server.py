from fastapi import FastAPI                         # FastAPI is a modern, fast (high-performance), web framework for building APIs with Python 3.6+ based on standard Python type hints.
from pydantic import BaseModel                      # Pydantic is used for data validation and settings management using Python type annotations.
from typing import List                             # List is used to specify that the employeesList will be a list of Employee objects.

app = FastAPI()                                     # Creating FastAPI instance to handle the requests same as express in NodeJS

class Employee(BaseModel):                          # Creating a model for Employee using Pydantic BaseModel
    id: int
    name: str
    salary: int
    designation: str


employeesList : List[Employee] = []                 # Initializing an empty list to store Employee objects. This will act as our in-memory database for this example.

@app.get("/")                                       # Defining a GET endpoint at the root path ("/") that returns a welcome message. This is useful for confirming that the API is running and accessible.
def root_path():
    return {"message": "Welcome to FastAPI Development"}

@app.get("/employees")                              # Defining a GET endpoint at the path "/employees" that returns the list of all employees. This allows clients to retrieve the current state of the employee data.
def getAllEmployees():
    return employeesList

@app.post("/employees")                             # Defining a POST endpoint at the path "/employees" that allows clients to add a new employee to the employeesList. The employee data is expected to be sent in the request body as JSON, and it will be validated against the Employee model.
def addEmployee(employee: Employee):
    employeesList.append(employee)
    return {"message": "Employee added successfully", "employee": employee}

@app.put("/employees/{employee_id}")                # Defining a PUT endpoint at the path "/employees/{employee_id}" that allows clients to update an existing employee's information based on their ID. The updated employee data is expected to be sent in the request body as JSON, and it will be validated against the Employee model.
def updateEmployeeById(emp_id: int, updated_employee: Employee):
    for index, employee in enumerate(employeesList):
        if employee.id == emp_id:
            employeesList[index] = updated_employee
            return {"message": "Employee updated successfully", "employee": updated_employee}
    return {"message": "Employee not found"}

@app.delete("/employees/{employee_id}")             # Defining a DELETE endpoint at the path "/employees/{employee_id}" that allows clients to delete an existing employee based on their ID.
def deleteEmployeeById(emp_id: int):
    for index, employee in enumerate(employeesList):
        if employee.id == emp_id:
            deleted_employee = employeesList.pop(index)
            return {"message": "Employee deleted successfully", "employee": deleted_employee}
    return {"message": "Employee not found"}
