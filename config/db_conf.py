from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from sqlalchemy.orm import sessionmaker

#链接数据库
#url
Async_DATABASE_URL = "mysql+aiomysql://root:003245ljd@localhost:3306/news_app?charset=utf8mb4"
#创建引擎
engine = create_async_engine(
    Async_DATABASE_URL,
    echo=True,
    pool_size=10,
    max_overflow=20,
    )
#创建会话
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)
#链接数据库
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

