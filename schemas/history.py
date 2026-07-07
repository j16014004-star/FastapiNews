from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

from schemas.news import NewItemBase
#post请求要校验类型 使用pydantic的BaseModel
class HistoryAddRequest(BaseModel):  #post请求里面有什么数据就定义什么字段
    news_id: int = Field(...,alias="newsId")

class HistoryList(NewItemBase):
    history_id: int = Field(alias="historyId")
    view_time: datetime = Field(alias="viewTime")
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
        ) 


class HistoryListResponse(BaseModel):
    list: list[HistoryList]
    total: int
    has_more: bool=Field(alias="hasMore")
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
        )