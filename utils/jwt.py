from datetime import datetime,timedelta
from jose.exceptions import JWTError
from jose import jwt
from config.setting import SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES

# 设置 Access Token 的过期时间，单位为分钟（由配置项指定）
ACCESS_TOKEN_EXPIRE = timedelta(
    minutes=ACCESS_TOKEN_EXPIRE_MINUTES
)

def create_access_token(data: dict):
    to_encode = data.copy()  # 拷贝原始数据以避免修改原数据
    expire = datetime.utcnow() + ACCESS_TOKEN_EXPIRE  # 计算过期时间
    to_encode.update({
        "exp": expire   # 将过期时间写入 payload（标准字段）
    })
    # 使用 jose.jwt 对 payload 进行加密，生成 JWT 字符串
    return jwt.encode(
        to_encode,    # 载荷数据（包含 exp, user_id 等）
        SECRET_KEY,   # 加密用的密钥（后端配置）
        algorithm=ALGORITHM  # 加密算法（一般为 HS256）
    )

def verify_token(token: str)->dict:
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        sub = payload.get("sub")
        if sub is None:
            raise JWTError("token 中缺少 sub 字段")
        return payload
    except JWTError:
        raise None  
    """
    生成 JWT 访问令牌（Access Token）

    前端与后端调用流程说明（以用户注册/登录为例）：

    前端执行顺序：
    1. 用户在注册/登录界面输入信息，点击提交
    2. 前端将用户信息通过 HTTP 请求发送到后端（如 /api/users/register 或 /api/users/login）
    3. 前端收到后端返回的数据，其中 data.token 字段即为 JWT 令牌
    4. 前端将 token 保存在本地（如 localStorage/sessionStorage/内存/或HTTPOnly Cookie）
    5. 后续需要访问受保护接口时，前端在请求头中加上 `Authorization: Bearer <token>` 进行身份认证

    后端执行顺序：
    1. 后端收到用户注册/登录请求后，完成相应的校验与处理
    2. 调用 create_access_token，传入需要加密进 token 的数据（如用户ID、用户名等）
    3. 在 create_access_token 内部，将数据复制一份
    4. 计算 Token 过期时间（当前时间 + 配置的有效分钟数）
    5. 数据字典添加 "exp" 字段，值为过期时间（JWT 标准的过期字段）
    6. 使用 jose.jwt.encode 对数据进行加密签名，生成 JWT 字符串
    7. 返回 JWT Token 给前端

    参数:
        data (dict): 需要写入 JWT 的数据载荷（如 {"user_id": 1, "username": "xxx"}）

    返回:
        str: 编码后的 JWT 字符串
    """