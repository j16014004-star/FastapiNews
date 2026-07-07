from sqlalchemy.ext.asyncio import AsyncSession
from models.news import NewsCategory
from sqlalchemy import select
from models.news import News
from sqlalchemy import func,update

#获取新闻分类列表
async def get_categories(db: AsyncSession,skip: int = 0,limit: int = 10):
    result = await db.execute(select(NewsCategory).offset(skip).limit(limit))
    return result.scalars().all()

#获取新闻列表
async def get_news(db: AsyncSession,category_Id: int,page: int = 1,page_size: int = 10):
    result = await db.execute(select(News).where(News.category_id==category_Id).offset(page).limit(page_size))
    return result.scalars().all()

#获取total数量
async def get_total(db: AsyncSession,category_Id: int):
    result = await db.execute(select(func.count(News.id)).where(News.category_id==category_Id))
    return result.scalar()

#获取新闻详情
async def get_news_detail(db: AsyncSession,id: int):
    result = await db.execute(select(News).where(News.id==id))
    return result.scalar()
#增加新闻浏览量
async def add_news_views(db: AsyncSession,id: int):
    result = await db.execute(update(News).where(News.id==id).values(views=News.views+1))
    await db.commit()
#获取相关新闻
async def get_related_news(db: AsyncSession,category_Id: int,id: int,limit: int = 5):
    result = await db.execute(
        select(News).where(News.category_id==category_Id).
        where(News.id!=id).
        order_by(News.publish_time.desc(),News.views.desc()).
        limit(limit)
        )
    return result.scalars().all()