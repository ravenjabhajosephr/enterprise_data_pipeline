import os
import logging
import pandas as pd
from extractor import DataExtractor
from validators import DataValidator
from config import file_paths, VALIDATION_CONFIG

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initiate summary file list variables
processed_files = []
skipped_files = []
raw_log_files = []

def print_pipeline_summary():
    print("\n" + "=" * 40)
    print("PIPELINE SUMMARY")
    print("=" * 40)

    print(f"Processed Files : {len(processed_files)}")
    print(f"Skipped Files   : {len(skipped_files)}")
    print(f"Raw Log Files   : {len(raw_log_files)}")

    print("\nProcessed:")
    for file in processed_files or ["None"]:
        print(f"  - {file}")

    print("\nSkipped:")
    for file in skipped_files or ["None"]:
        print(f"  - {file}")

    print("\nRaw Logs:")
    for file in raw_log_files or ["None"]:
        print(f"  - {file}")

    print("=" * 40)

def run_pipeline(file_path, config):
    logger.info("Pipeline started")
    file_name = os.path.basename(file_path)
    
    try:
        extractor = DataExtractor(file_path)
        result = extractor.extract()
        # print(result)
        logger.info(
            f"""
            File Name   : {result.get('file_name')}
            File Type   : {result.get('data_type')}
            Rows        : {result.get('file_row_count')}
            Columns     : {result.get('file_col_list')}
            """)
        # Skipping file validation for raw logs file
        if result.get('data_type') == 'raw_logs':
            raw_log_files.append(file_name)
            logger.info(f"Skipping file validation for raw logs file: {file_path}")
        else:
            validator = DataValidator(result.get("data"))
            validator.run_all_validations(config)
            processed_files.append(file_name)
        
        logger.info("Pipeline completed successfully")

    except ValueError as ve:
        skipped_files.append(file_name)
        logger.warning(f"Skipping file due to validation/extraction error: {file_path} | {ve}")


    except Exception as e:
        logger.error(f"Critical failure: {file_path} | {e}")

if __name__ == "__main__":     
    file_path = 'sample_data/attendance.json'
    config = VALIDATION_CONFIG
    run_pipeline(file_path, config)
    print_pipeline_summary()