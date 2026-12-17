import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

from mongo_db_handler import MongoDBHandler

mongo_db_handler = MongoDBHandler(
    os.environ["TEST_MONGO_URI"], os.getenv("TEST_MONGO_DB_NAME", "GreenHouse")
)

listed = mongo_db_handler.get_latest_doc_where("setpoints", {"type": "temperature"})
print(listed)