def extract_features(word):
    length = len(word)
    capitalized = int(word[:1].isupper())
    alphabetic = int(word.isalpha())

    features = [length, capitalized, alphabetic]

    return features

