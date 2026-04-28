"""
Data Preparation Script for Banking Intent Detection

This script:
1. Downloads BANKING77 dataset
2. Samples a subset
3. Preprocesses text
4. Splits into train/test
5. Saves to CSV files
"""

import argparse
import yaml
import pandas as pd
import numpy as np
from pathlib import Path
from datasets import load_dataset
from sklearn.model_selection import train_test_split
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_config(config_path):
    """Load configuration from YAML file"""
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    return config

def preprocess_text(text, lowercase=True):
    """Basic text preprocessing"""
    if lowercase:
        text = text.lower()
    # Add more preprocessing as needed
    return text.strip()

def prepare_data(config):
    """
    Prepare BANKING77 dataset
    """
    logger.info("Loading BANKING77 dataset...")
    
    # Load dataset
    dataset = load_dataset("banking77")
    df = pd.DataFrame({
        'text': dataset['train']['text'],
        'label': dataset['train']['label'],
        'intent': [dataset['train'].features['label'].names[i] for i in dataset['train']['label']]
    })
    
    logger.info(f"Original dataset size: {len(df)}")
    logger.info(f"Number of intents: {len(df['intent'].unique())}")
    
    # Sample subset
    sample_size = config['dataset']['sample_size']
    if sample_size and sample_size < len(df):
        df = df.sample(n=sample_size, random_state=config['dataset']['random_seed'])
        logger.info(f"Sampled dataset size: {len(df)}")
    
    # Preprocess text
    logger.info("Preprocessing text...")
    df['text'] = df['text'].apply(
        lambda x: preprocess_text(x, lowercase=config['preprocessing']['lowercase'])
    )
    
    # Create label to id mapping
    unique_intents = sorted(df['intent'].unique())
    label2id = {label: idx for idx, label in enumerate(unique_intents)}
    id2label = {idx: label for label, idx in label2id.items()}
    df['label_id'] = df['intent'].map(label2id)
    
    logger.info(f"Unique intents: {len(unique_intents)}")
    for intent, idx in label2id.items():
        count = (df['intent'] == intent).sum()
        logger.info(f"  {intent}: {count}")
    
    # Split data
    ratios = config['dataset']
    train_ratio = ratios['train_ratio']
    val_ratio = ratios['val_ratio']
    test_ratio = ratios['test_ratio']
    
    # Train/test split
    train_df, test_df = train_test_split(
        df,
        test_size=test_ratio,
        random_state=config['dataset']['random_seed'],
        stratify=df['intent']
    )
    
    # Val/train split
    if val_ratio > 0:
        val_size = val_ratio / (train_ratio + val_ratio)
        train_df, val_df = train_test_split(
            train_df,
            test_size=val_size,
            random_state=config['dataset']['random_seed'],
            stratify=train_df['intent']
        )
    
    logger.info(f"Train set: {len(train_df)}")
    logger.info(f"Test set: {len(test_df)}")
    if val_ratio > 0:
        logger.info(f"Val set: {len(val_df)}")
    
    # Save data
    output_dir = Path("sample_data")
    output_dir.mkdir(exist_ok=True)
    
    train_df[['text', 'intent', 'label_id']].to_csv(
        output_dir / "train.csv", index=False
    )
    test_df[['text', 'intent', 'label_id']].to_csv(
        output_dir / "test.csv", index=False
    )
    
    if val_ratio > 0:
        val_df[['text', 'intent', 'label_id']].to_csv(
            output_dir / "val.csv", index=False
        )
    
    # Save label mappings
    import json
    mappings = {
        'label2id': label2id,
        'id2label': {str(k): v for k, v in id2label.items()}
    }
    with open(output_dir / "label_mappings.json", 'w') as f:
        json.dump(mappings, f, indent=2)
    
    logger.info("Data preparation completed!")
    logger.info(f"Files saved to {output_dir}")
    
    return train_df, test_df, label2id, id2label

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/train.yaml")
    args = parser.parse_args()
    
    config = load_config(args.config)
    prepare_data(config)
