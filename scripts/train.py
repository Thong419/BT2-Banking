"""
Training Script for Banking Intent Detection with Unsloth

This script fine-tunes a model using Unsloth for efficient training.
"""

import argparse
import yaml
import json
import pandas as pd
import torch
from pathlib import Path
from datasets import Dataset
from transformers import TrainingArguments, TextClassificationPipeline
from trl import SFTTrainer
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_config(config_path):
    """Load configuration from YAML file"""
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    return config

def load_data(config):
    """Load preprocessed data"""
    train_df = pd.read_csv("sample_data/train.csv")
    test_df = pd.read_csv("sample_data/test.csv")
    
    with open("sample_data/label_mappings.json", 'r') as f:
        mappings = json.load(f)
    
    return train_df, test_df, mappings

def setup_model(config, num_labels):
    """
    Setup model with Unsloth
    """
    try:
        from unsloth import FastLanguageModel
    except ImportError:
        logger.error("Unsloth not installed. Please install it first.")
        raise
    
    model_name = config['model']['base_model']
    max_seq_length = config['model']['max_seq_length']
    dtype = config['model']['dtype']
    
    logger.info(f"Loading model: {model_name}")
    
    # Load model with Unsloth
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=model_name,
        max_seq_length=max_seq_length,
        dtype=dtype if dtype == "float16" else torch.float32,
        load_in_4bit=dtype == "float16",
    )
    
    # Setup for training
    model = FastLanguageModel.get_peft_model(
        model,
        r=config['lora']['r'],
        lora_alpha=config['lora']['lora_alpha'],
        lora_dropout=config['lora']['lora_dropout'],
        target_modules=config['lora']['target_modules'],
        bias=config['lora']['bias'],
        use_gradient_checkpointing=True,
        random_state=42,
    )
    
    logger.info("Model setup completed with LoRA")
    
    return model, tokenizer

def train(config):
    """Train the model"""
    
    # Load data
    logger.info("Loading data...")
    train_df, test_df, mappings = load_data(config)
    
    # Setup model
    num_labels = len(mappings['label2id'])
    model, tokenizer = setup_model(config, num_labels)
    
    # Prepare training data
    def prepare_dataset(df):
        def formatting_func(examples):
            texts = examples['text']
            formatted_texts = [f"Intent: {text}" for text in texts]
            return {"text": formatted_texts}
        
        dataset = Dataset.from_pandas(df)
        return dataset.map(formatting_func, batched=True)
    
    train_dataset = prepare_dataset(train_df)
    
    # Setup training arguments
    output_dir = Path(config['output']['output_dir'])
    output_dir.mkdir(exist_ok=True)
    
    training_args = TrainingArguments(
        output_dir=str(output_dir),
        per_device_train_batch_size=config['training']['batch_size'],
        gradient_accumulation_steps=config['training']['gradient_accumulation_steps'],
        learning_rate=config['training']['learning_rate'],
        num_train_epochs=config['training']['num_epochs'],
        warmup_ratio=config['training']['warmup_ratio'],
        weight_decay=config['training']['weight_decay'],
        max_grad_norm=config['training']['max_grad_norm'],
        logging_steps=config['output']['logging_steps'],
        save_strategy=config['output']['save_strategy'],
        save_total_limit=config['output']['save_total_limit'],
        optim=config['training']['optimizer'],
        lr_scheduler_type=config['training']['scheduler'],
        fp16=config['model']['dtype'] == "float16",
        report_to=["tensorboard"],
        seed=42,
    )
    
    # Setup trainer
    logger.info("Setting up trainer...")
    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        train_dataset=train_dataset,
        args=training_args,
        max_seq_length=config['model']['max_seq_length'],
        dataset_text_field="text",
        packing=False,
    )
    
    # Train
    logger.info("Starting training...")
    trainer.train()
    
    # Save model
    logger.info("Saving model...")
    model.save_pretrained(output_dir / "final_model")
    tokenizer.save_pretrained(output_dir / "final_model")
    
    # Save config and mappings
    with open(output_dir / "final_model" / "label_mappings.json", 'w') as f:
        json.dump(mappings, f, indent=2)
    
    # Save training config
    with open(output_dir / "training_config.yaml", 'w') as f:
        yaml.dump(config, f)
    
    logger.info(f"Training completed! Model saved to {output_dir / 'final_model'}")
    
    # Evaluate on test set
    logger.info("Evaluating on test set...")
    # Add evaluation code here
    
    return model, tokenizer

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/train.yaml")
    args = parser.parse_args()
    
    config = load_config(args.config)
    train(config)
