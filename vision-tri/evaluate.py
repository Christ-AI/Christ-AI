"""Évaluer le CNN du projet papier/plastique sur la partition de test."""
import argparse
from hashlib import sha256
from pathlib import Path
import numpy as np
from sklearn.metrics import confusion_matrix, f1_score
from tensorflow import keras

def image_hashes(folder):
    extensions = {".png", ".jpg", ".jpeg", ".bmp", ".gif"}
    return {sha256(p.read_bytes()).digest() for p in folder.rglob("*") if p.suffix.lower() in extensions}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train", type=Path, required=True)
    parser.add_argument("--test", type=Path, required=True)
    args = parser.parse_args()
    train_hashes = image_hashes(args.train)
    test_hashes = image_hashes(args.test)
    print("Images identiques (SHA-256) communes aux partitions :", len(train_hashes & test_hashes))
    dataset = keras.utils.image_dataset_from_directory(
        args.test, class_names=["paper", "plastic"], image_size=(128, 128),
        batch_size=32, shuffle=False, label_mode="binary")
    model = keras.models.load_model(Path(__file__).with_name("paper_plastic_cnn_final.keras"), compile=False)
    y_true, y_pred = [], []
    for images, labels in dataset:
        y_true.extend(labels.numpy().ravel())
        y_pred.extend((model(images, training=False).numpy().ravel() >= 0.5).astype(int))
    print("Matrice de confusion [paper, plastic] (lignes : observations)")
    print(confusion_matrix(y_true, y_pred, labels=[0, 1]))
    print(f"F1 macro {f1_score(y_true, y_pred, average='macro'):.4f}")
    print(f"Exactitude {np.mean(np.asarray(y_true) == y_pred):.4f}")

if __name__ == "__main__":
    main()
