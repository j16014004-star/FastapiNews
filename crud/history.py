#添加浏览记录
from re import A
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import delete, func, select
from models.history import History
from datetime import datetime

from models.news import News
async def post_add_history(db:AsyncSession,user_id:int,news_id:int):
    #先判断是否存在
    stmt = select(History).where(History.user_id == user_id,History.news_id == news_id)
    result = await db.execute(stmt)
    history = result.scalar_one_or_none()
    if history:
        history.view_time=datetime.now()
        await db.commit()
        await db.refresh(history)
        return history
    else:
        history = History(user_id=user_id,news_id=news_id)
        db.add(history)
        await db.commit()
        await db.refresh(history)
        return history

#获取浏览历史列表
async def get_list_history(db:AsyncSession,user_id:int,page:int,page_size:int):
    offset = (page-1)*page_size
    count_query = select(func.count(History.id)).where(History.user_id == user_id)
    result = await db.execute(count_query)
    total = result.scalar_one()
    query=(select(News,History.view_time.label('view_time'),History.id.label('history_id'))
    .join(History,News.id == History.news_id)
    .where(History.user_id == user_id)
    .order_by(History.view_time.desc())
    .offset(offset)
    .limit(page_size)
    )
    result = await db.execute(query)
    rows = result.all()
    return rows,total

#删除单条历史浏览记录
async def history_delete(
    db:AsyncSession,
    user_id:int,
    news_id:int
):
   querys=delete(History).where(History.news_id==news_id,History.user_id==user_id)
   res=await db.execute(querys)
   await db.commit()
   return res.rowcount > 0
#清空浏览历史
async def history_clear(
    db:AsyncSession,
    user_id:int
):
   querys=delete(History).where(History.user_id==user_id)
   res=await db.execute(querys)
   await db.commit()
   return res.rowcount > 0