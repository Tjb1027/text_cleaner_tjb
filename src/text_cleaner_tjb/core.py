from .utils import (
    clean_all_space,
    remove_spaces_between_chinese,
    normalize_zh_en_space
)

def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = clean_all_space(text)
    text = remove_spaces_between_chinese(text)
    text = normalize_zh_en_space(text)
    return text