
from dataclasses import dataclass

@dataclass
class PipelineConfig:
    listings_path: str = "data/raw/listings_sample.csv"
    segments_path: str = "data/raw/neighbourhood_segments.csv"
    output_path: str = "report/results.csv"
    report_path: str = "report/report.html"
        