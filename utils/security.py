from passlib.context import CryptContext
#密码加密
pwd_context = CryptContext(schemes=["bcrypt"],deprecated="auto")
#密码加密
def hash_password(password: str) -> str:
    return pwd_context.hash(password)
#密码验证
def verify_password(password: str,hashed_password: str) -> bool:
    return pwd_context.verify(password,hashed_password)