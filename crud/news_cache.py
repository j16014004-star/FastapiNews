from fastapi.encoders import jsonable_encoder
from sqlalchemy.ext.asyncio import AsyncSession
from cache.news_cache import get_news_category_cache, get_news_list_cache,set_news_category_cache, set_news_list_cache
from models.news import NewsCategory
from sqlalchemy import select
from models.news import News
from sqlalchemy import func,update

#获取新闻分类列表
async def get_categories(db: AsyncSession,skip: int = 0,limit: int = 10):
    #获取新闻分类缓存 调用get_news_category_cache()函数
    cache_data=await get_news_category_cache()
    if cache_data:
        return cache_data
    #如果缓存不存在，则从数据库中获取
    result = await db.execute(select(NewsCategory).offset(skip).limit(limit))
    data=result.scalars().all() #data是orm对象列表
    #将结果写入缓存
    if data:
        data=jsonable_encoder(data)  #将orm对象列表转换为字典列表
        await set_news_category_cache(data)
    return data 

#获取新闻列表
async def get_news(db: AsyncSession,category_Id: int,page: int = 1,page_size: int = 10):
    skip=page//page_size+1
    cache_data=await get_news_list_cache(category_Id,skip,page_size)
    if cache_data:
        return [News(**item)for item in cache_data]
    result = await db.execute(select(News).where(News.category_id==category_Id).offset(page).limit(page_size))
    data = result.scalars().all()
    if data:
        data=jsonable_encoder(data)  #将orm对象列表转换为字典列表
        await set_news_list_cache(category_Id,page,page_size,data)
    return data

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