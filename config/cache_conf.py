import json
from typing import Any
import redis.asyncio as redis

REDIS_HOST='localhost'
REDIS_PORT=6379
REDIS_DB=0
#创建redis连接对象
# 创建Redis异步客户端连接对象，decode_responses=True 用于自动将Redis返回的字节数据解码为字符串
redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True
)

#读取缓存字符串类型
async def get_cache_str(key:str):
    try:
        return await redis_client.get(key)
    except Exception as e:
        print(f"读取缓存字符串类型失败: {e}")
        return None

#读取字典类型
async def get_cache_dict(key:str):
    try:
        data=await redis_client.get(key)
        if data:
            return json.loads(data)
        return None
    except Exception as e:
        print(f"读取缓存字典类型失败: {e}")
        return None

#设置缓存
# 设置缓存的异步函数，支持设置普通值和字典/列表，支持过期时间设置，带详细注释
async def set_cache(key: str, value: Any, expire: int = 3600):
    try:
        # 如果value是字典或列表类型，需要先序列化成JSON字符串保存到Redis
        if isinstance(value, (dict, list)):
            value = json.dumps(value, ensure_ascii=False)  # 将value转换为JSON字符串，不转义非ASCII字符
        # 异步调用redis_client.set方法存储数据
        # 注意set方法的参数顺序为 key, value, ex (过期时间/秒)
        await redis_client.set(key, value, ex=expire)
        # 执行成功后返回True
        return True
    except Exception as e:
        # 捕获异常并打印错误信息
        print(f"设置缓存失败: {e}")
        # 出错时返回False
        return False