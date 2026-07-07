from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class UserRegister(BaseModel):
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str

#响应模型，将数据转换为json格式 用来定义data返回的数据结构
"""
"userInfo": {
      "id": 1,
      "username": "example_user",
      "bio": "这个人很懒，什么都没留下",
      "avatar": "https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg"
      """
#userinfo中的基础类，这是基本上用户模型的通用返回结果
class UserInfoBase(BaseModel):
    nickname: Optional[str] =Field(None,max_length=50,description="昵称")
    avatar: Optional[str] =Field(None,max_length=255,description="头像")
    gender: Optional[str] =Field(None,max_length=10,description="性别")
    bio: Optional[str] =Field(None,max_length=500,description="个人简介")

#userinfo的id,usename 模型 因为这两个不是每个都会返回这个 ，所有单独定义一个类
class UserInfoResponse(UserInfoBase):
    id: int
    username: str
    model_config = ConfigDict(
        from_attributes=True  #允许从orm模型中获取数据
        )

#data的模型
class UserResponse(BaseModel):
    token: str
    userinfo: UserInfoResponse = Field(...,alias="userInfo")
    #模型类配置
    model_config = ConfigDict(
        populate_by_name=True, #允许别名
        from_attributes=True  #允许从orm模型中获取数据
        )

#修改用户信息模型
class UserUpdate(BaseModel):
    nickname: Optional[str] = None
    avatar: Optional[str] = None
    gender: Optional[str] = None
    bio: Optional[str] = None

#修改用户密码
class UserChangePassword(BaseModel):
   # 修改密码的模型类
    old_password: str = Field(..., alias="oldPassword", description="旧密码")
    new_password: str = Field(..., min_length=6, alias="newPassword", description="新密码")