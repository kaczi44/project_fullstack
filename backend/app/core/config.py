import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://admin:admin@moja-baza:5432/backend_db"
)
