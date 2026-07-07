import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud.favorite import add_favorite, check_favorite, clear_favorite_list, delete_favorite, get_favorite_list
from models.favorit import Favorite
from models.users import User
from utils.auth import get_current_user
from utils.response import response
from schemas.favorite import FavoriteAddRequest, FavoriteListResponse

favorite_router = APIRouter(prefix="/api/favorite",tags=["新闻收藏"])

@favorite_router.get("/check")
async def favorite(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
    news_id: int=Query(...,alias="newsId")
):
    result=await check_favorite(db,user.id,news_id)
    return {
        "code": 200,
         "message": "success",
         "data": {
           "isFavorite": result
  }
}

#添加收藏
@favorite_router.post("/add")
async def favorite_add(
    data:FavoriteAddRequest,
    db:AsyncSession=Depends(get_db),
    user:User=Depends(get_current_user)
):
    favorite_data=await add_favorite(db,user.id,data.news_id)
    return response(message="收藏成功",data=favorite_data)

#删除收藏
@favorite_router.delete("/remove")
async def favorite_delete(
    news_id:int=Query(...,alias="newsId"),
    db:AsyncSession=Depends(get_db),
    user:User=Depends(get_current_user)
):
    result=await delete_favorite(db,user.id,news_id)
    if not result:
        raise HTTPException(status_code=404,detail="收藏不存在")
    return response(message="取消收藏成功")

#获取收藏列表
@favorite_router.get("/list")
async def favorite_list(
    db:AsyncSession=Depends(get_db),
    user:User=Depends(get_current_user),
    page:int=Query(1,ge=1),
    page_size:int=Query(10,ge=1,le=100,alias="pageSize")
):
    rows,total=await get_favorite_list(db,user.id,page,page_size)
    favorite_list=[{
        **news.__dict__,
        "favorite_time":favorite_time,
        "favorite_id":favorite_id
    }for news,favorite_time,favorite_id in rows]
    has_more=total>(page*page_size)
    data=FavoriteListResponse(list=favorite_list,total=total,has_more=has_more)
    return response(message="获取收藏列表成功",data=data)

# 清空用户收藏列表
@favorite_router.delete("/clear")
async def favorite_clear(
    db:AsyncSession=Depends(get_db),
    user:User=Depends(get_current_user)
):
    result=await clear_favorite_list(db,user.id)
    return response(message=f"清空了{result}条收藏列表成功")