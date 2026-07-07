from fastapi import APIRouter
from sqlalchemy.ext.asyncio import AsyncSession
from config.db_conf import get_db
from fastapi import Depends,Query
from crud.news import get_categories,get_news,get_total,get_news_detail,add_news_views,get_related_news
from crud import news_cache
#新闻路由
news_router = APIRouter(prefix="/api/news",tags=["新闻"])

#获取新闻分类列表
@news_router.get("/categories")
async def categories(db: AsyncSession = Depends(get_db),skip: int = 0,limit: int = 10):
    # categories = await get_categories(db,skip,limit)
    #用crud/news_cache.py中的get_categories()函数来调用缓存
    categories=await news_cache.get_categories(db,skip,limit)
    return {
        "code": 200,
        "message": "success", 
        "data":categories
    }

#获取新闻列表
@news_router.get("/list")
async def list(db: AsyncSession = Depends(get_db),category_Id=1,page: int = Query(default=1),page_Size: int =Query(default=10,le=100)):
    skip=(page-1)*page_Size
    # news_list = await get_news(db,category_Id,skip,page_Size)
    news_list = await news_cache.get_news(db,category_Id,page,page_Size)
    total=await get_total(db,category_Id)
    hasMore= (skip+len(news_list))<total
    return {
        "code": 200,
        "message": "success",
        "data":{
            "list":news_list,
             "total": total,
            "hasMore": hasMore
        }
    }
#获取新闻详情
@news_router.get("/detail")
async def detail(db: AsyncSession = Depends(get_db),id: int=1):
    news_detail = await get_news_detail(db,id)
    await add_news_views(db,news_detail.id)
    related_news = await get_related_news(db,news_detail.category_id,news_detail.id,limit=5)
    return {
    "code": 200,
    "message": "success",
    "data": {
        "id": news_detail.id,
        "title": news_detail.title,
        # "description": news_detail.description,
        "content": news_detail.content,
        "image": news_detail.image,
        "author": news_detail.author,
        "publishTime": news_detail.publish_time,
        "categoryId": news_detail.category_id,
        "views": news_detail.views,
        "relatedNews": related_news
    }
    }