"""
Inference Script for Banking Intent Detection

This script implements the IntentClassification class that:
- Loads a trained model checkpoint
- Takes an input message
- Returns predicted intent label
"""

import json
from pathlib import Path

import torch
from transformers import AutoTokenizer

class IntentClassification:
    """Intent Classification Model"""
    
    def __init__(self, model_path):
        """
        Initialize the model
        
        Args:
            model_path: Path to model checkpoint directory
        """
        self.model_path = model_path
        checkpoint_path = Path(model_path)

        print(f"Loading model from {checkpoint_path}")

        if not torch.cuda.is_available():
            raise RuntimeError(
                "This checkpoint was trained as a 4-bit Unsloth adapter and needs a CUDA GPU for inference. "
                "Please run inference in Google Colab or on a machine with an NVIDIA GPU."
            )

        # Load tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(checkpoint_path)

        # Load the base model that the adapter was trained on, then apply the adapter.
        from peft import PeftModel
        from transformers import AutoModelForCausalLM, BitsAndBytesConfig

        with open(checkpoint_path / "adapter_config.json", "r", encoding="utf-8") as f:
            adapter_config = json.load(f)

        base_model_name = adapter_config["base_model_name_or_path"]
        quantization_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_use_double_quant=True,
            bnb_4bit_quant_type="nf4",
        )

        base_model = AutoModelForCausalLM.from_pretrained(
            base_model_name,
            device_map="auto",
            quantization_config=quantization_config,
            torch_dtype=torch.float16,
        )
        self.model = PeftModel.from_pretrained(base_model, checkpoint_path)

        self.model.eval()
        
        # Load label mappings
        try:
            with open(checkpoint_path / "label_mappings.json", 'r') as f:
                mappings = json.load(f)
                self.id2label = {int(k): v for k, v in mappings['id2label'].items()}
                self.label2id = mappings['label2id']
        except FileNotFoundError:
            print("Warning: Label mappings not found. Using default labels.")
            self.id2label = {}
            self.label2id = {}
        
        self.device = torch.device("cuda")
        print(f"Model loaded on device: {self.device}\n")
    
    def __call__(self, message):
        """
        Predict intent label for input message
        
        Args:
            message (str): Input message
            
        Returns:
            str: Predicted intent label
        """
        # Format input with prompt
        prompt = f"""Below is a banking query. Classify the intent.

### Query:
{message}

### Intent:
"""
        
        # Tokenize input
        inputs = self.tokenizer(
            prompt,
            truncation=True,
            padding='max_length',
            max_length=512,
            return_tensors='pt'
        ).to(self.device)
        
        # Inference
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=20,
                temperature=0.1,
            )
        
        # Decode output
        result = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # Extract intent from output
        if "### Intent:" in result:
            predicted_label = result.split("### Intent:")[-1].strip().split("\n")[0]
        else:
            predicted_label = "unknown"
        
        return predicted_label


def main():
    """Example usage"""
    import argparse
    
    parser = argparse.ArgumentParser()
    parser.add_argument("--model_path", default="banking_intent_model", help="Path to model checkpoint")
    parser.add_argument("--message", default="I want to check my balance", help="Input message")
    args = parser.parse_args()
    
    # Initialize model
    model = IntentClassification(args.model_path)
    
    # Test on multiple examples
    test_messages = [
        "I want to check my account balance",
        "How do I reset my password?",
        "What is the exchange rate?",
        "I lost my debit card",
        "Can I transfer money to another account?",
    ]
    
    print("=" * 60)
    print("Banking Intent Detection - Inference Test")
    print("=" * 60)
    
    for msg in test_messages:
        predicted_label = model(msg)
        print(f"Message: {msg}")
        print(f"Predicted Intent: {predicted_label}\n")


if __name__ == "__main__":
    main()
