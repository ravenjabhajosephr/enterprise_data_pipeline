VALIDATION_CONFIG = {
    "columns": ["EmployeeID", "Name", "Date", "CheckIn", "CheckOut", "Status"],
    "no_nulls": ["EmployeeID", "Date"],
    "dtypes": {
        "EmployeeID": "object",
        "Date": ["datetime64[ns]","object"]
    },
    "no_duplicates": ["EmployeeID", "Date"]
}