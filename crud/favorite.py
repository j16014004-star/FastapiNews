from fastapi import HTTPException
from models.favorit import Favorite
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import delete, func, insert, select

from models.news import News
#查询用户是否收藏过新闻
async def check_favorite(
    db: AsyncSession, 
    user_id: int, 
    news_id: int
    ):
    stmt= select(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result=await db.execute(stmt)
    return result.scalar_one_or_none() is not None

#添加收藏
async def add_favorite(
    db: AsyncSession,
    user_id: int,
    news_id: int
    ):
    favorite=Favorite(user_id=user_id,news_id=news_id)
    db.add(favorite)
    await db.commit()
    await db.refresh(favorite)
    return favorite
#删除收藏
async def delete_favorite(
    db: AsyncSession,
    user_id: int,
    news_id: int
    ):
    stmt=delete(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result=await db.execute(stmt)
    await db.commit()
    return result.rowcount > 0
 
 #获取收藏列表
async def get_favorite_list(
    db: AsyncSession,
    user_id: int,
    page:int,
    page_size:int
    ):
    #统计总量
    total_stmt=select(func.count()).where(Favorite.user_id == user_id)
    total_result=await db.execute(total_stmt)
    total=total_result.scalar_one()
    #联表查询获取收藏列表
    offset=(page-1)*page_size
    # 构建SQLAlchemy查询语句，获取用户收藏的新闻列表，带详细注释
    query = (
        # 选择需要返回的字段：新闻ID、收藏创建时间（重命名为favorite_time）、收藏记录ID（重命名为favorite_id）
        select(
            News,
            Favorite.created_at.label('favorite_time'),
            Favorite.id.label('favorite_id')
        )
        # 通过新闻ID与收藏表进行内连接，拿到属于用户的所有收藏新闻
        .join(Favorite, News.id == Favorite.news_id)
        # 只筛选当前用户的收藏记录
        .where(Favorite.user_id == user_id)
        # 按收藏时间倒序排列，最新收藏的排在最前面
        .order_by(Favorite.created_at.desc())
        # 计算偏移量，实现分页查询
        .offset(offset)
        # 限制返回的条数，根据每页page_size设置
        .limit(page_size)
    )
    result=await db.execute(query)
    rows=result.all()
    return rows,total

#清空用户收藏列表
async def clear_favorite_list(
    db: AsyncSession,
    user_id: int
    ):
    stmt=delete(Favorite).where(Favorite.user_id == user_id)
    result=await db.execute(stmt)
    await db.commit()
    return result.rowcount > 0