def extract_features(word):
    length = len(word)
    capitalized = int(word[:1].isupper())
    alphabetic = int(word.isalpha())

    prefix = int(word.startswith(("ng", "ma", "ipa", "is", "paki", "pag", "ka")))
    suffix = int(word.endswith(("it", "in", "ng", "sya", "sa", "a")))

    features = [length, capitalized, alphabetic, prefix, suffix]

    return features

