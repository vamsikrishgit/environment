from fastapi import FastAPI, Body, Query, HTTPException, status
from pydantic import BaseModel
from typing import Literal, Annotated
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
db = list()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===============================
# Models
# ===============================

class EmployeeBase(BaseModel):
    employee_name: str | None = None
    age: int | None = None
    gender: Literal["Male", "Female", "Other"] | None = None
    department: str | None = None
    salary: float | None = None


class EmployeeAdd(EmployeeBase):
    employee_name: str
    age: int
    gender: Literal["Male", "Female", "Other"]
    department: str
    salary: float


class EmployeeUpdate(EmployeeBase):
    pass


class EmployeeView(EmployeeBase):
    employee_id: int | None = None


# ===============================
# Add Employee
# ===============================

@app.post("/add-employee", response_model=EmployeeView)
async def add_employee(
    request_body: Annotated[EmployeeAdd, Body()]
):
    try:
        employee_data = request_body.model_dump()
        employee_data["employee_id"] = len(db) + 1
        db.append(employee_data)
        return employee_data
    except Exception as e:
        raise e


# ===============================
# View Employees
# ===============================

@app.get("/view-employee", response_model=list[EmployeeView])
async def view_employees():
    try:
        return db
    except Exception as e:
        raise e


# ===============================
# Update Employee (PATCH)
# ===============================

@app.patch("/update-employee-salary", response_model=EmployeeView)
async def update_employee_salary(
    employee_id: Annotated[int, Query()],
    request_body: Annotated[EmployeeUpdate, Body()]
):
    try:
        for employee in db:
            if employee["employee_id"] == employee_id:
                
                # Update only salary
                employee["salary"] = request_body.salary

                return employee

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Employee ID: {employee_id} Not exists"
        )

    except Exception as e:
        raise


# ===============================
# Delete Employee
# ===============================

@app.delete("/delete-employee")
async def delete_employee(
    employee_id: Annotated[int, Query()],
):
    try:
        for index, employee in enumerate(db):
            if employee["employee_id"] == employee_id:
                db.pop(index)
                return {"message": f"Employee ID: {employee_id} deleted successfully"}

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Employee ID: {employee_id} Not exists"
        )

    except Exception as e:
        raise