from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from datetime import datetime
class NewItemBase(BaseModel):
    id: int
    title: str
    description: Optional[str]=None
    author: Optional[str]=None
    category_id : int=Field(...,alias="categoryId")
    views:int
    publish_time:Optional[datetime]=Field(...,alias="publishTime")
    model_config=ConfigDict(
        populate_by_name=True,
        from_attributes=True
        )