def extract_features(word):
    length = len(word)
    capitalized = int(word[:1].isupper())
    alphabetic = int(word.isalpha())

    prefix = int(word.lower().startswith(("ng", "ma", "ipa", "is", "paki", "pag", "ka", "ini", "na", "may")))
    suffix = int(word.lower().endswith(("it", "in", "ng", "sya", "sa", "ma", "la", "ga", "nda")))

    features = [length, capitalized, alphabetic, prefix, suffix]

    return features

