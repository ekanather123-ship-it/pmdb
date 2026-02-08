from ingestion.models import StagingRecord


def detect_columns(source_file_id: int):
    """
    Returns unique column names present in the uploaded file
    """
    records = (
        StagingRecord.objects
        .filter(source_file_id=source_file_id)
        .values_list("raw_data", flat=True)
    )

    columns = set()

    for row in records:
        columns.update(row.keys())

    return sorted(columns)