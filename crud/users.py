from fastapi import Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.users import UserChangePassword, UserLogin, UserRegister, UserUpdate
from models.users import User
from sqlalchemy import select, update
from utils.security import hash_password,verify_password
#检查用户是否存在
async def check_user_exists(db: AsyncSession,username: UserRegister):
    user = await db.execute(select(User).where(User.username==username))
    return user.scalar_one_or_none()
#用户注册
async def register_user(db: AsyncSession,user: UserRegister):
    user = User(username=user.username,password=hash_password(user.password))
    db.add(user)    
    await db.commit()
    await db.refresh(user)
    return user
#用户登录,检查用户名密码是否正确
async def login_user(db: AsyncSession,user:UserLogin):
    #检查用户名是否存在
    users=await check_user_exists(db,user.username) #返回用户对象
    if not users:
        return None
    #检查密码是否正确
    if not verify_password(user.password,users.password):
        return None
    return users
"""
    async def get_token_data(token: str = Depends(oauth2_scheme)):

    只做一件事：返回 token 里的数据（不查数据库）
    payload = decode_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="token无效或已过期")

    return payload  """
#jew解析完后在数据库查询用户信息
async def get_user_by_id(db: AsyncSession, user_id: int):
    return await db.get(User, user_id)

#修改用户信息
async def update_user_msg(db: AsyncSession,userdata:UserUpdate,user_id:int):
    query=update(User).where(User.id==user_id).values(**userdata.model_dump(
        exclude_none=True,
        exclude_unset=True
    ))
    result=await db.execute(query)
    await db.commit()
    if result.rowcount==0:
        raise HTTPException(status_code=400,detail="修改用户信息失败")
    return await db.get(User,user_id)


#修改用户密码
async def change_user_password(
# 修改密码：验证旧密码 -> 新密码加密 -> 修改密码
    db: AsyncSession,
    user: User,
    old_password: str,
    new_password: str
):
    if not verify_password(old_password, user.password):
        return False
 
    hashed_new_pwd = hash_password(new_password)
    user.password = hashed_new_pwd
 
    # 更新：由 SQLAlchemy 真正接管这个 User 对象，确保可以 commit
    # 规避 session 过期或关闭导致的不能提交的问题
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return True