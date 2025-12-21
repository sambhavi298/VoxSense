# VoxSense: Vocal Emotion Recognition Using Deep Learning

VoxSense is a vocal emotion recognition system built using deep learning and extensive speech datasets. The project aims to classify emotion states from vocal audio by leveraging neural networks and robust data management workflows.

---

## Overview

VoxSense focuses on mapping short speech segments to discrete emotion categories (such as neutral, happy, angry, sad) using end‑to‑end deep learning models. It emphasizes reproducible data pipelines, scalable preprocessing, and clear experiment tracking, making it suitable both as a research prototype and an engineering‑style project.

---

## Features

- Deep learning models for emotion classification from vocal inputs (e.g., CNN/RNN/CRNN architectures on spectrograms or extracted features).
- Integration of large datasets such as **CREMA‑D** and other labeled speech emotion corpora to improve accuracy and generalizability.
- Automated preprocessing, encoding, and evaluation pipelines for scalable experimentation on large speech datasets.
- Timestamped session tracking and logging to ensure reproducibility and efficient data collection.

---

## Repository Structure

_Adapt these paths to match your current files if they differ._

- `src/data/`
  - Dataset loaders and preprocessing utilities for CREMA‑D and other speech emotion datasets (file discovery, splits, label mapping, feature extraction).

- `src/models/`
  - Model definitions (e.g., CNN/CRNN models operating on log‑Mel spectrograms or MFCC features).

- `src/train.py`
  - Training script that builds the model, loads datasets, runs training epochs, and saves checkpoints and logs.

- `src/evaluate.py`
  - Evaluation script for computing accuracy, F1 scores, and per‑class metrics on validation/test sets.

- `src/infer.py`
  - Inference script that takes a `.wav` file as input and prints the predicted emotion label.

- `requirements.txt`
  - Python dependencies (e.g., `torch`, `torchaudio` or `librosa`, `numpy`, `pandas`, `scikit-learn`, `tqdm`, `matplotlib`).

- `experiments/`
  - (Optional) Directory for experiment configs, logs, and trained checkpoints.

- `notebooks/`
  - (Optional) Jupyter notebooks for exploratory data analysis and prototyping.

---

## Setup

1. **Clone the repository**

```bash
git clone https://github.com/sambhavi298/VoxSense.git
cd VoxSense
```

2. **Create and activate a virtual environment**

```bash
python -m venv .venv
source .venv/bin/activate # Windows: .venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

Ensure that PyTorch is installed with CUDA support if you plan to train or evaluate models on GPU.

---

## Datasets

VoxSense is designed to work primarily with the **CREMA‑D** dataset and can be extended to additional corpora.

Example directory layout:

```
data/
  crema-d/
    AudioWAV/
      1001_DFA_ANG_XX.wav
      1001_DFA_DIS_XX.wav
      ...
    metadata.csv
  <other_dataset_name>/
    ...
```

Update dataset paths via command‑line arguments or config files as appropriate for your setup.

---

## Training

Use the main training script to train an emotion recognition model on CREMA‑D (adjust arguments to match your code):

```bash
python -m src.train \
  --dataset crema-d \
  --data_root ./data/crema-d \
  --batch_size 32 \
  --epochs 50 \
  --lr 1e-3 \
  --model crnn \
  --output_dir experiments/voxsense_run1
```

Typical training behavior:

- Loads train/validation splits from CREMA‑D (and optionally other datasets).
- Applies preprocessing and feature extraction (e.g., resampling, normalization, log‑Mel spectrograms).
- Trains the neural network and logs loss/accuracy per epoch.
- Saves the best checkpoint (e.g., `best_model.pt`) and metrics in `experiments/voxsense_run1/`.

---

## Evaluation

After training, evaluate a saved checkpoint on the validation or test set:

```bash
python -m src.evaluate \
  --checkpoint experiments/voxsense_run1/best_model.pt \
  --dataset crema-d \
  --data_root ./data/crema-d \
  --batch_size 64
```

The evaluation script should report:

- Overall accuracy
- Macro/micro F1 scores
- Optionally, per‑class metrics and a confusion matrix saved as an image or CSV.

---

## Inference on a Single Audio File

To run inference on a single `.wav` file:

```bash
python -m src.infer \
  --checkpoint experiments/voxsense_run1/best_model.pt \
  --audio_path path/to/example.wav
```

This script:

- Loads the trained model and corresponding preprocessing pipeline.
- Extracts features from the given audio file.
- Outputs the predicted emotion label (e.g., `happy`, `angry`, `sad`, `neutral`).

You can later wrap this logic behind a small web demo (Streamlit/Gradio) or a REST API for live usage.

---

## Key Design Points

- **End‑to‑end pipeline:** From raw `.wav` files to emotion predictions, including preprocessing, model training, and evaluation.
- **Dataset flexibility:** Support for combining multiple speech emotion datasets to improve robustness and coverage of different speakers and recording conditions.
- **Reproducible experiments:** Timestamped experiment folders and consistent configuration management to reproduce runs and compare models.

---

## Future Work

- Add more advanced architectures (e.g., transformer‑based audio encoders or conformer models).
- Integrate data augmentation strategies such as SpecAugment, background noise injection, and time‑stretching.
- Provide a lightweight REST API (FastAPI/Flask) and/or web demo for interactive emotion recognition.
- Export models to ONNX or TorchScript for deployment on resource‑constrained devices.

---

## Contact

For questions, suggestions, or collaboration, please open an issue on the GitHub repository or reach out via email.
