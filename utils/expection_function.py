from sqlalchemy.exc import IntegrityError,SQLAlchemyError
from fastapi import HTTPException
from utils.exception import handle_http_exception
from utils.exception import handle_integrity_error
from utils.exception import handle_sqlalchemy_exception
from utils.exception import handle_unhandled_exception
#注册全局异常处理函数  在main.py中使用
def register_exception_handlers(app):
    app.add_exception_handler(HTTPException,handle_http_exception)
    app.add_exception_handler(IntegrityError,handle_integrity_error)
    app.add_exception_handler(SQLAlchemyError,handle_sqlalchemy_exception)
    app.add_exception_handler(Exception,handle_unhandled_exception)