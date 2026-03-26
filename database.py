import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import scoped_session, sessionmaker
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Get database URL from environment or use default
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./test.db')

try:
    # Create SQLAlchemy engine
    engine = create_engine(DATABASE_URL, convert_unicode=True)
    logger.info(f"Database engine created with URL: {DATABASE_URL}")

    # Create session factory
    db_session = scoped_session(
        sessionmaker(autocommit=False, autoflush=False, bind=engine)
    )

    # Base class for all models
    Base = declarative_base()
    Base.query = db_session.query_property()

    def init_db():
        """Initialize the database, creating all tables."""
        try:
            logger.info("Initializing database tables")
            Base.metadata.create_all(bind=engine)
            logger.info("Database tables created successfully")
            return True
        except Exception as e:
            logger.error(f"Database initialization failed: {e}")
            return False

    def close_db_connection():
        """Close the database session."""
        try:
            db_session.remove()
            logger.info("Database session closed")
        except Exception as e:
            logger.error(f"Error closing database session: {e}")

except Exception as e:
    logger.error(f"Failed to set up database connection: {e}")
    raise
