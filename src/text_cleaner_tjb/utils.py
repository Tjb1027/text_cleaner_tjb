import re

def remove_spaces_between_chinese(text: str) -> str:
    text = re.sub(r'(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])', '', text)
    text = re.sub(r'(?<=[\u4e00-\u9fff])\s+(?=[，。！？；："“”‘’（）【】])', '', text)
    text = re.sub(r'(?<=[，。！？；："“”‘’（）【】])\s+(?=[\u4e00-\u9fff])', '', text)
    return text

def normalize_zh_en_space(text: str) -> str:
    text = re.sub(r'([\u4e00-\u9fff])([a-zA-Z0-9])', r'\1 \2', text)
    text = re.sub(r'([a-zA-Z0-9])([\u4e00-\u9fff])', r'\1 \2', text)
    return text

def clean_all_space(text: str) -> str:
    return re.sub(r'\s+', ' ', text).strip()