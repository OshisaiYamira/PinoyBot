import csv
import random
from pinoybot import tag_language
from features import extract_features
from sklearn.tree import DecisionTreeClassifier

with open("pinoybot_words.csv", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))

sentence_ids = sorted({
    int(row["sentence_id"]) for row in rows
})

random.Random(0).shuffle(sentence_ids)

#setup the 70-15-15 splt thing
train_ids = sentence_ids[:24]
val_ids = sentence_ids[24:29]
test_ids = sentence_ids[29:]

train = []
val = []
test = []

for row in rows:
    sentence_id = int(row["sentence_id"])

    if sentence_id in train_ids:
        train.append(row)

    elif sentence_id in val_ids:
        val.append(row)

    elif sentence_id in test_ids:
        test.append(row)

#turn training data to readable format
X_train = [] #featrures
y_train = [] #correct labels

for row in train:
    word = row["word"]
    label = row["label"]

    features = extract_features(word)

    X_train.append(features)
    y_train.append(label)

model = DecisionTreeClassifier(random_state=0)
model.fit(X_train, y_train)

#the meat
words = []
actual_labels = []

for row in val:
    words.append(row["word"])
    actual_labels.append(row["label"])

X_val = []
for word in words:
    features = extract_features(word)
    X_val.append(features)

predicted_labels = model.predict(X_val)

#accuracy test
correct = 0
for i in range(len(actual_labels)):
    if actual_labels[i] == predicted_labels[i]:
        correct += 1
accuracy = correct / len(actual_labels)

print("Correct predictions:", correct)
print("Total predictions:", len(actual_labels))
print("Accuracy:", accuracy * 100, "%")