from fastapi import APIRouter, HTTPException, status
from sqlalchemy.sql.operators import le
from crud.history import get_list_history, history_clear, history_delete, post_add_history
from schemas.history import HistoryAddRequest, HistoryListResponse
from sqlalchemy.ext.asyncio import AsyncSession
from utils.auth import get_current_user
from models.users import User
from fastapi import Depends
from config.db_conf import get_db
from utils.response import response
from fastapi import Query
history_router = APIRouter(prefix="/api/history",tags=["浏览历史"])
#添加浏览历史
@history_router.post("/add")
async def add_history(
    data:HistoryAddRequest, 
    db:AsyncSession=Depends(get_db),
    user:User=Depends(get_current_user)
):
    result = await post_add_history(db,user.id,data.news_id)
    return response(message="添加浏览历史成功",data=result)
#获取浏览历史列表
@history_router.get("/list")
async def get_history_list(
    db:AsyncSession=Depends(get_db),
    user:User=Depends(get_current_user),
    page:int=Query(1),
    page_size:int=Query(10,le=100,alias="pageSize")
):
    rows,total = await get_list_history(db,user.id,page,page_size)
    history_list=[{
        **news.__dict__,
        "view_time":view_time,
        "history_id":history_id
    }for news,view_time,history_id in rows]
    has_more=total>(page*page_size)
    data=HistoryListResponse(list=history_list,total=total,has_more=has_more)
    return response(message="获取浏览历史列表成功",data=data)

#删除单条浏览历史
@history_router.delete("/delete/{news_id}")
async def delete_history(
    news_id:int,
    user:User=Depends(get_current_user),
    db:AsyncSession=Depends(get_db)
    ):
    res=await history_delete(db,user.id,news_id)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="历史不存在")
    return response(message="删除成功")

#清空浏览历史
@history_router.delete("/clear")
async def clear_history(
    db:AsyncSession=Depends(get_db),
    user:User=Depends(get_current_user)
    ):
    res=await history_clear(db,user.id)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="历史不存在")
    return response(message="清空浏览历史成功")