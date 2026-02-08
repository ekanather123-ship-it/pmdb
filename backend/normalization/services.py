from ingestion.models import StagingRecord, ColumnMapping
from normalization.models import NormalizedRecord
import re


def normalize_source_file(source_file_id):
    mappings = ColumnMapping.objects.all()

    staging_records = StagingRecord.objects.filter(
        source_file_id=source_file_id
    ).select_related("source_file")

    created = 0

    for record in staging_records:
        
        if hasattr(record, "normalized"):
            continue

        normalized_data = {}

        for mapping in mappings:
            source_col = mapping.source_column
            target_field = mapping.target_field

            value = record.raw_data.get(source_col)

            if value is None:
                continue

            # 🔹 FIELD-LEVEL NORMALIZATION 
            if target_field == "phone":
                normalized_data["phone"] = normalize_phone(value)

            elif target_field == "email":
                normalized_data["email"] = normalize_email(value)

            else:
                normalized_data[target_field] = str(value).strip()

        NormalizedRecord.objects.create(
            staging_record=record,
            **normalized_data
        )

        created += 1

    return created


def validate_normalized_records():
    invalid_count = 0

    for record in NormalizedRecord.objects.all():
        errors = []

        # customer must exist
        if not record.customer:
            errors.append("Missing customer")

        # project name mandatory
        if not record.project_name or not record.project_name.strip():
            errors.append("Missing project name")

        # unit number mandatory
        if not record.unit_number or not record.unit_number.strip():
            errors.append("Missing unit number")

        if errors:
            record.is_valid = False
            record.validation_errors = ", ".join(errors)
            invalid_count += 1
        else:
            record.is_valid = True
            record.validation_errors = ""

        record.save(update_fields=["is_valid", "validation_errors"])

    return invalid_count

def normalize_phone(raw_phone):
    if not raw_phone:
        return None

    phone = str(raw_phone)

    # Remove all non-numeric characters
    phone = re.sub(r"\D", "", phone)

    # Reject garbage / short values
    if len(phone) < 9:
        return None

    # UAE normalization rules
    if phone.startswith("971"):
        return "+" + phone

    if phone.startswith("05") and len(phone) == 10:
        return "+971" + phone[1:]

    if phone.startswith("5") and len(phone) == 9:
        return "+971" + phone

    # Anything else is invalid
    return None
def normalize_email(email: str | None) -> str | None:
    if not email:
        return None

    email = email.strip().lower()

    if "@" not in email:
        return None

    return email