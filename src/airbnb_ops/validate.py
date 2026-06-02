
import numpy as np
import pandas as pd

def validate_summary(summary):
    log1 = summary.empty
    log2 = ~(np.all(summary.columns == ['neighbourhood', 'num_listings', 'avg_price', 'median_price',
       'avg_minimum_nights', 'availability_365_avg', 'total_reviews',
       'reviews_per_listing', 'tourism_segment', 'priority_level']))
    log3 = ~(np.all(summary['neighbourhood'].notna()))
    log4 = ~(np.all(summary['num_listings'] > 0))
    log5 = ~(np.all(summary['avg_price'] >= 0))
    log6 = ~(np.all(summary['availability_365_avg'].between(0, 365)))
    final_log = bool(np.any([log1, log2, log3, log4, log5, log6]))

    if final_log:
        print("Condition failed")
    else: 
        print("Valid!")
    