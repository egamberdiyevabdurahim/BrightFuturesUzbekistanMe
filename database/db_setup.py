from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from database.config import DATABASE_URL


# echo=False in production so it doesn't spam your terminal, but True is good for debugging
engine = create_async_engine(DATABASE_URL, echo=False)

# This is what you will import into your handlers to save/read data
AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)