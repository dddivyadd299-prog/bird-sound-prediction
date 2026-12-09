import os
import joblib
import numpy as np
import librosa
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score, StratifiedKFold

DATA_DIR = "dataset"
EXTS = (".wav", ".mp3", ".ogg", ".oga", ".flac")


def extract_features(path):
    y, sr = librosa.load(path, sr=22050, duration=10)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=40)
    return np.concatenate([mfcc.mean(axis=1), mfcc.std(axis=1)])


X, labels = [], []
for species in sorted(os.listdir(DATA_DIR)):
    folder = os.path.join(DATA_DIR, species)
    if not os.path.isdir(folder):
        continue
    for f in os.listdir(folder):
        if f.lower().endswith(EXTS):
            try:
                X.append(extract_features(os.path.join(folder, f)))
                labels.append(species)
            except Exception as e:
                print("Skipped", f, e)

X = np.array(X)
print(f"Loaded {len(X)} recordings, {len(set(labels))} species")

model = RandomForestClassifier(n_estimators=300, random_state=42)

# Dataset is small, so use 3-fold cross-validation instead of one split
cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)
scores = cross_val_score(model, X, labels, cv=cv)
print(f"Cross-validation accuracy: {scores.mean() * 100:.1f}%")

model.fit(X, labels)
joblib.dump(model, "bird_model.joblib")
print("Model saved")