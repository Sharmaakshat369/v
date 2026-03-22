def combine_texts(data_dict):
    """
    Combine multiple text sections into one context
    """
    return "\n\n".join(data_dict.values())


def safe_get(data, key, default=""):
    """
    Safely get value from dict
    """
    return data[key] if key in data else default