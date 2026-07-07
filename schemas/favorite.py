from pydantic import BaseModel, ConfigDict, Field
from schemas.news import NewItemBase
from datetime import datetime
#定义收藏类通用返回值模型
class Favorite(BaseModel):
    is_favorite: bool = Field(..., alias="isFavorite")


#post请求要校验类型 使用pydantic的BaseModel
class FavoriteAddRequest(BaseModel):
    news_id: int = Field(..., alias="newsId")


#收藏列表项模型
class FavoriteListItem(NewItemBase):
    favorite_time: datetime = Field(..., alias="favoriteTime")
    favorite_id: int = Field(..., alias="favoriteId")
    model_config=ConfigDict(
        populate_by_name=True,
        from_attributes=True
        )
#获取收藏列表返回值模型
class FavoriteListResponse(BaseModel):
    list:list[FavoriteListItem]
    total: int
    has_more: bool=Field(...,alias="hasMore")
    model_config=ConfigDict(
        populate_by_name=True,
        from_attributes=True
        )