
import numpy as np
import pandas as pd
from src.airbnb_ops.transform import merge_tables
from src.airbnb_ops.pii import PII
from src.airbnb_ops.validate import validate_summary

listings = pd.read_csv('data/raw/listings_sample.csv')
segments = pd.read_csv('data/raw/neighbourhood_segments.csv')
listings = PII(listings)  
neighbourhood_level_summary = merge_tables(listings= listings, segments= segments)
print(validate_summary(neighbourhood_level_summary))
neighbourhood_level_summary.to_csv('data/processed/airbnb_neighbourhood_summary.csv')
            
report_content = '''
            Everything has been done according to pipeline that we first
            created different py files that perform PII, transform and validation tasks 
            finally put all together and get result
'''

with open('reports/hw01_a_run_report.md', 'w') as f:
    f.write(report_content)
            