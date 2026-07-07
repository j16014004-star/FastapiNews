from config.cache_conf import get_cache_dict
from typing import List,Dict,Any, Optional
from config.cache_conf import set_cache

CATEGORY_CACHE_KEY='news_categories'
#新闻分类缓存
async def get_news_category_cache():
    return await  get_cache_dict(CATEGORY_CACHE_KEY)


#写入新闻分类缓存   
async def set_news_category_cache(data:List[Dict[str,Any]],expire:int=7200):
    return await set_cache(CATEGORY_CACHE_KEY,data,expire)

# key: str, value: Any, expire: int = 3600


NEWS_LIST_CACHE_KEY='news_list' 
#读取新闻列表缓存
async def get_news_list_cache(
    category_id:Optional[int],
    page:int,
    page_size:int,
):
    category=category_id if category_id is not None else 'all'
    key=f'{NEWS_LIST_CACHE_KEY}_{category}_{page}_{page_size}'
    return await get_cache_dict(key)
#新闻列表缓存
#参数需要key=news_list_${category_id}_${page}_${page_size} lsit[Dict],expire=3600
#写入缓存
async def set_news_list_cache(
    category_id:Optional[int],
    page:int,
    page_size:int,
    data:List[Dict[str,Any]],
    expire:int=3600
    ):
    category=category_id if category_id is not None else 'all'
    key=f'{NEWS_LIST_CACHE_KEY}_{category}_{page}_{page_size}'
    return await set_cache(key,data,expire)