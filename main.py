from fastapi import FastAPI
from routers.history import history_router
from routers.news import news_router
from fastapi.middleware.cors import CORSMiddleware
from routers.users import users_router
from utils.expection_function import register_exception_handlers
from routers.favorite import favorite_router
app = FastAPI()
#注册全局异常处理函数
register_exception_handlers(app)
#加中间件 允许跨域请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(news_router)
app.include_router(users_router)
app.include_router(favorite_router)
app.include_router(history_router)