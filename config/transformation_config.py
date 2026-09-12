import pandas as pd

COLUMN_MAPPING = {
    "EmployeeID": "employee_id",
    "Name": "employee_name",
    "Date": "attendance_date",
    "CheckIn": "check_in",
    "CheckOut": "check_out",
    "Status": "attendance_status"
}

LATE_THRESHOLD = pd.to_datetime("09:00")
