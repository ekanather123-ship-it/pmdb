from ingestion.services import ingest_files
from normalization.services import normalize_records
from customers.processor import build_customers
from properties.processor import build_properties

def run_full_pipeline():
    ingest_files()
    normalize_records()
    build_customers()
    build_properties()