from database import get_connection
from fastapi import APIRouter

router = APIRouter()
 
@router.get("/employees")
def get_employees():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id,name,email FROM employee"
    )

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [
        {
            "id": row[0],
            "name": row[1],
            "email": row[2]
        }
        for row in rows
    ]

@router.get("/employees/{id}")
def get_employee(id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id,name,email
        FROM employee
        WHERE id=?
        """,
        (id,)
    )

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "id": row[0],
        "name": row[1],
        "email": row[2]
    }
@router.put("/employees/{id}")
def update_employee(
        id: int,
        employee: Employee):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE employee
        SET name=?,
            email=?
        WHERE id=?
        """,
        (
            employee.name,
            employee.email,
            id
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    return {
        "message": "Employee updated"
    }
@router.delete("/employees/{id}")
def delete_employee(id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM employee
        WHERE id=?
        """,
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return {
        "message": "Employee deleted"
    }