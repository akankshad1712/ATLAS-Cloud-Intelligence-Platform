from atlas_api.database import check_database_connection

if check_database_connection():
    print("ATLAS PostgreSQL connection successful!")