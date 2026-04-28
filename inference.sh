#!/bin/bash

# Inference script for Banking Intent Detection

CONFIG=${1:-"configs/inference.yaml"}
MESSAGE=${2:-"I want to check my account balance"}

echo "Running inference..."
python scripts/inference.py --config $CONFIG --message "$MESSAGE"
