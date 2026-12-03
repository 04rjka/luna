#!/bin/bash
set -e
psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" <<EOF
CREATE SCHEMA auth;
CREATE ROLE auth_user LOGIN PASSWORD '$AUTH_DB_PASSWORD';
CREATE ROLE api_user  LOGIN PASSWORD '$API_DB_PASSWORD';
GRANT ALL ON SCHEMA auth TO auth_user;
ALTER ROLE auth_user SET search_path = auth;
GRANT ALL ON SCHEMA public TO api_user;
GRANT USAGE ON SCHEMA auth TO api_user;
EOF