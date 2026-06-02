
import pandas as pd
import hashlib

def PII(listings):            
    listings = listings.drop(columns= 'host_name')
    listings['host_key'] = listings['host_id'].astype(str).apply(lambda x: hashlib.sha256(x.encode()).hexdigest())
    listings = listings.drop(columns= 'host_id')
    return listings
    