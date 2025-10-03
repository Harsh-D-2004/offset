import uuid
from models.record_model import RecordCreate

def generate_uuid(record : RecordCreate):
    namespace = uuid.UUID("12345678-1234-5678-1234-567812345678")
    name = f"{record.project_name}|{record.registry}|{record.vintage}|{record.quantity}"
    return str(uuid.uuid5(namespace, name))