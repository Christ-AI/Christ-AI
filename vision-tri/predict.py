"""Classer une image avec le modèle Keras publié."""
import argparse
from pathlib import Path
import tensorflow as tf


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    args = parser.parse_args()
    image = tf.io.decode_image(tf.io.read_file(str(args.image)), channels=3, expand_animations=False)
    batch = tf.expand_dims(tf.image.resize(image, [128, 128], method="bilinear"), 0)
    model = tf.keras.models.load_model(Path(__file__).with_name("paper_plastic_cnn_final.keras"), compile=False)
    score = float(model(batch, training=False).numpy()[0, 0])
    label = "plastic" if score >= 0.5 else "paper"
    print(f"Classe prédite : {label} | score de sortie pour plastic : {score:.4f}")


if __name__ == "__main__":
    main()
