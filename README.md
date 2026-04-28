# Banking Intent Detection with Unsloth

Fine-tuning a text classification model on the BANKING77 dataset using Unsloth for efficient LLM fine-tuning.

## Project Overview

This project implements intent detection for banking queries using:

- **Dataset**: BANKING77
- **Framework**: Unsloth (for memory-efficient fine-tuning)
- **Model**: A transformer-based text classifier

## ⚡ Quick Start (Google Colab - RECOMMENDED)

**The easiest and fastest way to run this project:**

1. Open Google Colab: https://colab.research.google.com/
2. Click **"File"** → **"Open Notebook"**
3. Upload **`banking_intent_train.ipynb`** from this repo
4. Run all cells from top to bottom
5. Download the trained model and results

**Why Google Colab?**

- ✅ Free GPU (Tesla K80/T4/P100)
- ✅ No installation needed
- ✅ Pre-installed libraries
- ✅ Runs in minutes (not hours)

## Local Setup Instructions (Alternative)

### 1. Environment Setup

```bash
# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Data Preparation

Prepare your dataset:

```bash
python scripts/preprocess_data.py --config configs/train.yaml
```

This will:

- Download/load the BANKING77 dataset
- Sample a subset for training
- Preprocess and clean the text
- Split into train/test sets
- Save to `sample_data/`

### 3. Model Training

Fine-tune the model:

```bash
python scripts/train.py --config configs/train.yaml
```

Or using the shell script:

```bash
bash train.sh
```

**Training Configuration** (see `configs/train.yaml`):

- Batch size
- Learning rate
- Number of epochs
- Max sequence length
- Optimizer details
- Regularization techniques

### 4. Model Inference

Test the trained model:

```bash
python scripts/inference.py --config configs/inference.yaml
```

Or using the shell script:

```bash
bash inference.sh
```

**Example usage**:

```python
from scripts.inference import IntentClassification

model = IntentClassification('configs/inference.yaml')
result = model("I want to check my account balance")
print(f"Predicted intent: {result}")
```

## Project Structure

```
banking-intent-unsloth/
├── scripts/
│   ├── train.py              # Training script
│   ├── inference.py          # Inference script
│   └── preprocess_data.py    # Data preparation
├── configs/
│   ├── train.yaml            # Training configuration
│   └── inference.yaml        # Inference configuration
├── sample_data/
│   ├── train.csv             # Training data
│   └── test.csv              # Test data
├── train.sh                  # Training shell script
├── inference.sh              # Inference shell script
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Results

- **Test Accuracy**: [To be filled after training]
- **Model Checkpoint**: [Path to saved model]
- **Training Time**: [To be filled]

## Video Demonstration

[Link to Google Drive video - to be added]

The video demonstrates:

- How to run the inference script
- Example input message
- Predicted intent label
- Final test set accuracy

## Notes

- The model is fine-tuned using Unsloth for memory-efficient training
- Sample size and hyperparameters can be adjusted in `configs/train.yaml`
- Make sure you have sufficient GPU memory (recommended: 12GB+)

## References

- [Unsloth Official Guide](https://github.com/unslothai/unsloth)
- [BANKING77 Dataset](https://huggingface.co/datasets/banking77)
- [Hugging Face Transformers](https://huggingface.co/transformers/)

## Video demo on Drive

https://drive.google.com/file/d/1WPaKi-EdFBxTC3UzOuhRd_OawJkSf3fD/view?usp=sharing
