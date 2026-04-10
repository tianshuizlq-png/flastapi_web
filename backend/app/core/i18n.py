from pathlib import Path

import i18n

# 配置i18n
i18n.set('locale', 'zh')
i18n.set('fallback', 'zh')
i18n.set('filename_format', '{locale}.json')

# 设置翻译文件路径
translations_path = Path(__file__).parent.parent / 'translations'
translations_path.mkdir(exist_ok=True)
i18n.set('translation_path', str(translations_path))

# 加载翻译文件
i18n.load_path.append(str(translations_path))

def gettext(key, **kwargs):
    """获取翻译文本"""
    return i18n.t(key, **kwargs)

def set_locale(locale):
    """设置当前语言"""
    i18n.set('locale', locale)

def get_locale():
    """获取当前语言"""
    return i18n.get('locale')