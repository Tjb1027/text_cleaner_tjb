from text_cleaner_tjb import clean_text

if __name__ == "__main__":
    test_str = "我 的 库 名 是 text_cleaner_tjb 1.0.0 版 本"
    result = clean_text(test_str)
    print("清洗后：", result)