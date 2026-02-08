import pandas as pd
from .models import SourceFile, StagingRecord


def ingest_excel(source_file_id: int):
    source_file = SourceFile.objects.get(id=source_file_id)
    file_path = source_file.file.path

    sheets = pd.read_excel(file_path, sheet_name=None,dtype=str)

    records = []

    for sheet_name, df in sheets.items():
        df.columns = [str(c).strip() for c in df.columns]

        for idx, row in df.iterrows():
            clean_row = {}

            for key, value in row.items():
                clean_row[key] = None if pd.isna(value) else str(value).strip()

            records.append(
                StagingRecord(
                    source_file=source_file,
                    sheet_name=sheet_name,   # 👈 CRITICAL
                    row_number=idx + 1,
                    raw_data=clean_row
                )
            )

    StagingRecord.objects.bulk_create(records)
    return len(records)