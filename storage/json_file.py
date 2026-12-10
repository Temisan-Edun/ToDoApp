from models.data_models import To_Storage
import json
from pathlib import Path


DATA_FILES = Path('task_data')
FILES = DATA_FILES / 'records.json'

def create_storage():
   DATA_FILES.mkdir(parents=True, exist_ok=True)

def load_file():
   if not DATA_FILES.exists():
      return To_Storage()

   data = FILES.read_text(encoding='utf-8')

   return To_Storage.model_validate_json(data.strip())


def save_file(data):
   create_storage()

   FILES.write_text(
      data.model_dump_json(indent=4),
      encoding='utf-8'
   )
