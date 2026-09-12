import pandas as pd
import logging
from config.transformation_config import COLUMN_MAPPING, LATE_THRESHOLD

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataTransformer:

    def __init__(self, df):
        self.df = df.copy()
    
    def _standardize_columns(self):
        
        try:
            logger.info(f"Column name standardization initiated")

            self.df = self.df.rename(columns = COLUMN_MAPPING)
            logger.info(f"Renamed columns: {self.df.columns}")
        except Exception as e:
            raise RuntimeError(f"Error during data cleansing: {e}") 
        logger.info(f"Standardizing column names completed")
            

    def _clean_strings(self):
        logger.info(f"Data cleansing initiated")
        
        try:
            # strip all rows in dataframe
            str_df_columns = self.df.select_dtypes(include="object").columns

            for col in str_df_columns:  
                self.df[col] = self.df[col].str.strip()

            # Normalise text format for the columns employee_name & attendance_status
            self.df["employee_name"] = self.df["employee_name"].str.title() 
            self.df["attendance_status"] = self.df["attendance_status"].str.capitalize()

            # Null handling
            self.df["employee_name"] = self.df["employee_name"].fillna("Unknown")
        except Exception as e:
            raise RuntimeError(f"Error during data cleansing: {e}") 
        logger.info(f"Data cleansing completed")

    def _convert_dtypes(self):
        logger.info(f"Data type conversion initiated")
        try:
            # Convert attendance_status dtype: object > datetime64[ns]
            self.df["attendance_date"] = pd.to_datetime(self.df["attendance_date"], format="%Y-%m-%d", errors="coerce")
            # Convert check_in & check_out dtype: object > datetime.time
            self.df["check_in"] = pd.to_datetime(self.df["check_in"], format="%H:%M", errors="coerce")
            self.df["check_out"] = pd.to_datetime(self.df["check_out"], format="%H:%M", errors="coerce")
        except Exception as e:
            raise RuntimeError(f"Error during data type conversions: {e}")
        logger.info(f"Data type conversion completed")

    def _add_derived_fields(self):
        logger.info(f"Data derivation initiated")

        try:
            # Calculcate working hours from check_in and check_out
            self.df["working_hours"] = self.df["check_out"] - self.df["check_in"]

            # Set late_flag, if check_in > 09:00
            self.df["is_late"] = (
                self.df["check_in"].dt.time > LATE_THRESHOLD.time()
            ) 
        except Exception as e:
            raise RuntimeError(f"Error while adding data derived fields: {e}")
        logger.info(f"Data derivation completed")

    def transform(self):
        logger.info("Transformer layer initiated")
        self._standardize_columns()
        self._clean_strings()
        self._convert_dtypes()
        self._add_derived_fields()
        logger.info(f"transformer datatype: {type(self.df)}")
        logger.info("Transformer layer completed")
        return self.df
        