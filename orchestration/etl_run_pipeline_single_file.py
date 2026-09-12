import os
import logging
import pandas as pd
from config.extraction_config import FILE_PATHS 
from config.validation_config import VALIDATION_CONFIG
from extraction.extractor import DataExtractor
from validation.validators import DataValidator
from transformation.transformer import DataTransformer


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
        extractor_result = extractor.extract()
        # print(extractor_result)
        logger.info(
            f"""
            File Name   : {extractor_result.get('file_name')}
            File Type   : {extractor_result.get('data_type')}
            Rows        : {extractor_result.get('file_row_count')}
            Columns     : {extractor_result.get('file_col_list')}
            """)
        # Skipping file validation for raw logs file
        if extractor_result.get('data_type') == 'raw_logs':
            raw_log_files.append(file_name)
            logger.info(f"Skipping file validation and transformation for raw logs file: {file_path}")
            return 
        else:
            validator = DataValidator(extractor_result.get("data"))
            validator_result = validator.validate(config)
        
        if validator_result.empty: # Used Dataframe.empty attribute to check for df is empty (returns True, if empty. Else False)
            raise ValueError(f"No/Invalid data from Validation layer")
        else:
            transformer = DataTransformer(validator_result)
            transformer_result = transformer.transform()
            processed_files.append(file_name)
            logger.info(f"Transformer Dataframe size: {transformer_result.size}")
            logger.info(f"\n{transformer_result.to_string()}")
        logger.info("Pipeline completed successfully")

    except ValueError as ve:
        skipped_files.append(file_name)
        logger.warning(f"Skipping file due to validation/extraction error: {file_path} | {ve}")


    except Exception as e:
        logger.error(f"Critical failure: {file_path} | {e}")

if __name__ == "__main__":     
    file_path = FILE_PATHS[2]
    # print(file_path)
    config = VALIDATION_CONFIG
    run_pipeline(file_path, config)
    print_pipeline_summary()