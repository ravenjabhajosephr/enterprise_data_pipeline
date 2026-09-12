from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SAMPLE_DATA_DIR = BASE_DIR / "extraction" / "sample_data"

FILE_PATHS = [
    str(SAMPLE_DATA_DIR / "attendance.csv"),
    str(SAMPLE_DATA_DIR / "attendance.txt"),
    str(SAMPLE_DATA_DIR / "attendance_logs.txt"),
    str(SAMPLE_DATA_DIR / "attendance.json"),
    str(SAMPLE_DATA_DIR / "attendance.xlsx")
]

# print(FILE_PATHS[0])