#!/bin/bash
set -e

DUMP_FILE="dump.sql"

if [ ! -f "$DUMP_FILE" ]; then
  echo "Dump file $DUMP_FILE not found!"
  exit 1
fi

if [ -f .env ]; then
  set -a
  source .env
  set +a
else
  echo ".env file not found!"
  exit 1
fi

echo "Using DB_USER=$DB_USER DB_NAME=$DB_NAME"

docker exec -i postgres psql -U "$DB_USER" -d postgres -c "DROP DATABASE IF EXISTS $DB_NAME;"

docker exec -i postgres psql -U "$DB_USER" -d postgres -c "CREATE DATABASE $DB_NAME;"

sed -i "s/OWNER TO userdb/OWNER TO $DB_USER/g" "$DUMP_FILE"

docker exec -i postgres psql -U "$DB_USER" -d "$DB_NAME" < "$DUMP_FILE"

echo "Database restored successfully."
