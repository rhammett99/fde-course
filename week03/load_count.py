def load_count(text):
    try:
        return int(text)
    except:
        return None


for text in ["12", "0", "4x"]:
    print("open findings:", load_count(text))