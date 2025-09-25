
# Updating the database for the update
alembic upgrade head

#!/bin/bash
# Launch the application
uvicorn main:app --reload --host 0.0.0.0 --port 8000
