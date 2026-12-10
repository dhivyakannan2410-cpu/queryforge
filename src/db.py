import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_engine():
    """Create and return a SQLAlchemy database engine."""
    db_user = os.getenv("MYSQL_USER")
    db_password = os.getenv("MYSQL_PASSWORD")
    db_host = os.getenv("MYSQL_HOST")
    db_port = os.getenv("MYSQL_PORT")
    db_name = os.getenv("MYSQL_DATABASE")
    
    connection_string = f"mysql+mysqlconnector://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    
    # Create engine
    engine = create_engine(connection_string, echo=False)
    return engine

if __name__ == "__main__":
    # Test the connection
    try:
        engine = get_engine()
        with engine.connect() as conn:
            print("✅ Successfully connected to the MySQL database!")
    except Exception as e:
        print(f"❌ Failed to connect: {e}")
