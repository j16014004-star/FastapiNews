#封装通用响应格式
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

def response(message="success", data=None):
    content = {
        "code": 200,
        "message": message,
        "data": data #data内容复杂要定义一个模型类来调用
    }
    return JSONResponse(content=jsonable_encoder(content))
      # jsonable_encoder 的作用：
    # FastAPI 内部很多时候需要将 Python 的数据结构（如 dict、模型对象、datetime 等）处理为可以被 JSON 正确序列化的数据类型，
    # jsonable_encoder 会把这些数据结构转换为纯 Python 基础类型（比如将 datetime 转为字符串，Pydantic 模型转为 dict），
    # 以确保内容最终能被转为标准 JSON 响应格式。
    #
    # JSONResponse 的作用：
    # JSONResponse 是 FastAPI 提供的一个 Response 类型，用于生成 application/json 格式的 HTTP 响应。
    # 它会自动把 content 参数序列化为 JSON 并设置响应头为 application/json。
    #
    # 在本函数 response 中：
    # 首先用 jsonable_encoder(content) 将 content 转换为可 JSON 序列化的格式，
    # 然后用 JSONResponse 包装，最终返回一个标准、统一的 JSON 响应给前端。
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