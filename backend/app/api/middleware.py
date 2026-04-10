from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.i18n import set_locale, get_locale

class LanguageMiddleware(BaseHTTPMiddleware):
    """语言中间件，根据请求头或查询参数设置语言"""
    async def dispatch(self, request: Request, call_next):
        # 从请求头获取语言
        lang = request.headers.get('Accept-Language', get_locale()).split(',')[0].split('-')[0]
        
        # 从查询参数获取语言（优先级更高）
        if 'lang' in request.query_params:
            lang = request.query_params.get('lang')
        
        # 支持的语言列表
        supported_languages = ['en', 'zh']
        
        # 如果语言不在支持列表中，使用默认语言
        if lang not in supported_languages:
            lang = get_locale()
        
        # 设置语言
        set_locale(lang)
        
        # 继续处理请求
        response = await call_next(request)
        
        # 在响应头中设置语言
        response.headers['Content-Language'] = lang
        
        return response