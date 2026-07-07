from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import DateTime,Integer,String,Column,ForeignKey,Text
from datetime import datetime

#新闻分类模型 数据库链接模型

#基类
class Base(DeclarativeBase):
    created_at = Column(DateTime,default=datetime.now)
    updated_at = Column(DateTime,default=datetime.now,onupdate=datetime.now)


#新闻分类列表模型
class NewsCategory(Base):
    __tablename__ = "news_category"
    id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True,nullable=False,autoincrement=True)
    name: Mapped[str] = mapped_column(String(100),nullable=False)
    sort_order: Mapped[int] = mapped_column(Integer,nullable=False,default=0)


#新闻列表模型和新闻详情模型
class News(Base):
    __tablename__ = "news"
    id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True,nullable=False,autoincrement=True)
    title: Mapped[str] = mapped_column(String(255),nullable=False)
    description: Mapped[str] = mapped_column(String(255),nullable=False)
    content: Mapped[str] = mapped_column(Text,nullable=False)
    image: Mapped[str] = mapped_column(String(255),nullable=False)
    author: Mapped[str] = mapped_column(String(100),nullable=False)
    category_id: Mapped[int] = mapped_column(Integer,ForeignKey("news_category.id"),nullable=False)
    views: Mapped[int] = mapped_column(Integer,default=0,nullable=False)
    publish_time: Mapped[datetime] = mapped_column(DateTime,nullable=False)