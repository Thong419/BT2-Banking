#!/bin/bash

# Training script for Banking Intent Detection

echo "Starting data preparation..."
python scripts/preprocess_data.py --config configs/train.yaml

echo "Starting model training..."
python scripts/train.py --config configs/train.yaml

echo "Training completed!"
