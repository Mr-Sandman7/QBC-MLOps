
import pandas as pd 
            
def merge_tables(listings:pd.DataFrame, segments:pd.DataFrame):
    neighbourhood_level_summary = pd.DataFrame()
    neighbourhood_level_summary['neighbourhood'] = listings.groupby('neighbourhood')['listing_id'].max().index
    neighbourhood_level_summary['num_listings'] = listings.groupby('neighbourhood')['listing_id'].count().values
    neighbourhood_level_summary['avg_price'] = listings.groupby('neighbourhood')['price'].mean().values
    neighbourhood_level_summary['median_price'] = listings.groupby('neighbourhood')['price'].median().values
    neighbourhood_level_summary['avg_minimum_nights'] = listings.groupby('neighbourhood')['minimum_nights'].mean().values
    neighbourhood_level_summary['availability_365_avg'] = listings.groupby('neighbourhood')['availability_365'].mean().values
    neighbourhood_level_summary['total_reviews'] = listings.groupby('neighbourhood')['number_of_reviews'].sum().values
    neighbourhood_level_summary['reviews_per_listing'] = listings.groupby('neighbourhood')['number_of_reviews'].mean().values
    neighbourhood_level_summary = pd.merge(neighbourhood_level_summary, segments, left_on='neighbourhood', right_on= 'neighbourhood', how='inner')
    
    return neighbourhood_level_summary
    