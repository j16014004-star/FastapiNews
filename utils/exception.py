from re import DEBUG
import traceback
from fastapi import HTTPException,Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError,IntegrityError
from starlette import status

"""
{
  "code": 200,
  "message": "注册成功",
  "data": {
    "token": "用户访问令牌",
    "userInfo": {
      "id": 1,
      "username": "example_user",
      "bio": "这个人很懒，什么都没留下",
      "avatar": "https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg"
    }
  }
}
"""

DEBUG_MODE = True #是否开启调试模式,开启后会打印详细的错误信息

#业务层面处理http异常，
async def handle_http_exception(request:Request,exc:HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code":exc.status_code,
            "message":exc.detail,
            "data":None
        }
    )

#数据库完整性约束异常处理，一般用于用户注册时，用户名已存在
async def handle_integrity_error(request:Request,exc:IntegrityError):
    error_msg = str(exc.orig)#获取原始错误信息
    if "username_UNIQUE" in error_msg or "Duplicate entry" in error_msg:
        detail = "用户名已存在"
    elif "FOREIGN KEY" in error_msg:
        detail = "关联数据不存在"
    else:
        detail = "数据冲突，请检查输入"
    error_data=None
    if DEBUG_MODE:
        error_data = {
            "error_type": "IntegrityError",
            "error_message": error_msg,
            "path":str(request.url)
        }
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "code":400,
            "message":detail,
            "data":error_data
        }
    )

#处理sqlalchemy异常，一般用于数据库操作失败
async def handle_sqlalchemy_exception(request:Request,exc:SQLAlchemyError):
    error_data=None
    if DEBUG_MODE:
        error_data = {
            "error_type": type(exc),
            "error_detail": str(exc),
            "traceback": traceback.format_exc(),
            "path":str(request.url)
        }
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "code":500,
            "message":"数据库操作失败，请稍后重试",
            "data":error_data
        }
    )

#处理未被捕获的异常，一般用于未被捕获的异常
async def handle_unhandled_exception(request:Request,exc:Exception):
    error_data=None
    if DEBUG_MODE:
        error_data = {
            "error_type": type(exc),
            "error_detail": str(exc),
            "traceback": traceback.format_exc(),
            "path":str(request.url)
        }
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "code":500,
            "message":"服务器内部错误，请稍后重试",
            "data":error_data
        }
    )