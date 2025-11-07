# VoxSense

**Vocal Emotion Recognition Using Deep Learning**

## Overview

VoxSense is a vocal emotion recognition system built using deep learning and extensive speech datasets. The project aims to classify emotion states from vocal audio by leveraging neural networks and robust data management workflows.

## Features

- Develops and trains deep learning models for emotion classification from vocal inputs
- Integrates large datasets such as Crema-D and Irl Dataset to boost accuracy and generalizability
- Automates preprocessing, encoding, and evaluation of speech emotion data for scalable use
- Implements timestamped session tracking to ensure reproducibility and efficient data collection

## Structure

- `Crema-D/`, `Irl Dataset/`, and `Datasets/`: Source speech emotion datasets  
- `Model and Data processing/`, `Source Code/`: Training, evaluation, and preprocessing code  
- `evaluation_reports/`, `output/`, `logs/`: Model evaluation outputs and logs  
- `video_emotion.py`: Demo/utility script for video-based emotion recognition

## Getting Started

1. Clone the repository and install required Python libraries.
2. Place dataset files in the corresponding directories.
3. Run preprocessing and training scripts from `Source Code/` or `Model and Data processing/`.
4. Evaluate results in `evaluation_reports/` and test with sample files in `test files/`.

## Requirements

- Python 3.x
- Deep learning libraries (e.g., TensorFlow, Keras, or PyTorch)

## Citation

If you use VoxSense in your research, please credit the repository and its contributors.
