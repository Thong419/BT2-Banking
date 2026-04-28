# Training Summary

## Dataset
- Total samples: 500
- Unique intents: 77
- Train set: 400
- Test set: 100

## Model Configuration
- Base model: mistral-7b
- Max sequence length: 512
- LoRA rank: 16
- LoRA alpha: 32
- LoRA dropout: 0.05

## Training Configuration
- Batch size: 4
- Learning rate: 5e-5
- Epochs: 3
- Optimizer: adamw_8bit
- Scheduler: linear

## Results
- Test Accuracy: 2.00%
- Correct predictions: 2/100

## Sample Intents
- Refund_not_showing_up
- activate_my_card
- age_limit
- apple_pay_or_google_pay
- atm_support
- automatic_top_up
- balance_not_updated_after_bank_transfer
- balance_not_updated_after_cheque_or_cash_deposit
- beneficiary_not_allowed
- cancel_transfer
