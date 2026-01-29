# from sqlalchemy.ext import 
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.ext.asyncio import async_sessionmaker
# from sqlalchemy.orm import as
from app.models.template import Base

db_url = "postgresql+asyncpg://postgres:123@localhost:5432/task01"

engine = create_async_engine(
    db_url,
    echo=False
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_db():
    async with AsyncSessionLocal as session:
        yield session
    
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
if __name__ == "__main__":
    import asyncio
    async def start_db():
        await init_db()
    asyncio.run(start_db())
