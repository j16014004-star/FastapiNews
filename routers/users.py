from fastapi import APIRouter, status
from pydantic import model_validator
from schemas.users import UserChangePassword, UserLogin, UserRegister, UserUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends,Query
from config.db_conf import get_db
from crud.users import change_user_password, check_user_exists, login_user,register_user, update_user_msg
from models.users import User
from fastapi import HTTPException
from utils.auth import get_current_user
from utils.jwt import create_access_token
from schemas.users import UserResponse,UserInfoResponse
from utils.response import response
#注册用户
users_router = APIRouter(prefix="/api/user",tags=["用户"])
@users_router.post("/register")
async def register(userdata:UserRegister,db: AsyncSession = Depends(get_db)):
    #检查用户名是否存在
    user_exists = await check_user_exists(db,userdata.username)
    if user_exists:
        raise HTTPException(status_code=400,detail="用户已存在")
    #注册用户
    user = await register_user(db,userdata) 
    #生成访问令牌
    token = create_access_token(
        {
            "sub": str(user.id),
        }
    )
    response_data=UserResponse(
        token=token,
        userinfo=UserInfoResponse.model_validate(user)
        )
    return response(message="注册成功",data=response_data)

    #用户登录
@users_router.post("/login")
async def login(userdata:UserLogin,db: AsyncSession = Depends(get_db)):
    #检查用户名字，密码是否存在
    user=await login_user(db,userdata)
    if not user:
        raise HTTPException(status_code=400,detail="用户名错误，或密码错误")
    token=create_access_token(
        {
         "sub": str(user.id),
        }
    )
    response_data=UserResponse(
        token=token,
        userinfo=UserInfoResponse.model_validate(user)
    )
    return response(message="登录成功",data=response_data)

#获取用户信息
@users_router.get("/info")
async def get_user_info(current_user: User = Depends(get_current_user)):
    return response(message="获取用户信息成功",data=UserInfoResponse.model_validate(current_user))

#修改用户信息
@users_router.put("/update")
async def update_user_info(
    userdata:UserUpdate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)):
    updata_user=await update_user_msg(db,userdata,user.id)
    return response(message="修改用户信息成功",data=UserInfoResponse.model_validate(updata_user))
 
#修改用户密码
@users_router.put("/password")
async def change_password(
    password_data: UserChangePassword,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    res_change_pwd = await change_user_password(
        db,
        user,
        password_data.old_password,
        password_data.new_password
    )
 
    if not res_change_pwd:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="修改密码失败，请检查旧密码"
        )
 
    return response(message="修改密码成功")