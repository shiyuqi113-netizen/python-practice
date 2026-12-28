import pathlib


EXTENSION_CATEGORIES = {
    "图片": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "文档": [".pdf", ".doc", ".docx", ".txt", ".md"],
    "数据": [".csv", ".xlsx", ".json", ".xml"],
    "压缩包": [".zip", ".rar", ".7z", ".gz"],
    "代码": [".py", ".js", ".html", ".css"],
}

def category_for(name):
    name_suffix = pathlib.Path(name).suffix.lower()
    for k,v in EXTENSION_CATEGORIES.items():
        if name_suffix in v:
            return k
    return "其他"
