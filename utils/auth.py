from fastapi import Header, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from jose import jwt, JWTError

from config.setting import SECRET_KEY, ALGORITHM
from config.db_conf import get_db
from crud.users import get_user_by_id
from models.users import User


def decode_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None


async def get_current_user(
    authorization: str = Header(...),
    db: AsyncSession = Depends(get_db)
) -> User:

    # 1️⃣ 提取 token
    token = authorization.replace("Bearer ", "")

    # 2️⃣ 解析 JWT
    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="token无效或已过期")

    # 3️⃣ 拿 user_id
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="token缺少用户信息")

    # 4️⃣ 查数据库（交给 crud）
    user = await get_user_by_id(db, int(user_id))

    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")

    return user