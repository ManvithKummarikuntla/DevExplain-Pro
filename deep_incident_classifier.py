if _tokenizer is None and TOKENIZER_PATH.exists():
    import json
    with open(TOKENIZER_PATH, "r") as f:
        data = json.load(f)     # dict
    
    # Convert dict → JSON string
    from tensorflow.keras.preprocessing.text import tokenizer_from_json
    _tokenizer = tokenizer_from_json(json.dumps(data))
