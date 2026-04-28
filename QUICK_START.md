# 🚀 Hướng Dẫn Chạy Project - Banking Intent Detection

## CÁCH NHANH NHẤT (Google Colab - Khuyến Nghị)

### Bước 1: Mở Google Colab

- Truy cập: https://colab.research.google.com/
- Hoặc đăng nhập Google Drive → click chuột phải → "More" → "Google Colaboratory"

### Bước 2: Upload Notebook

1. Trong Google Colab, click **"File"** → **"Upload notebook"**
2. Chọn file `banking_intent_train.ipynb` từ thư mục project

### Bước 3: Chạy Các Cell

**Các bước chính:**

1. **Cell 1: Setup Environment**
   - Cài đặt PyTorch, Transformers, Unsloth
   - Thời gian: ~2-3 phút

2. **Cell 2: Mount Google Drive (Optional)**
   - Nếu muốn lưu model vào Drive

3. **Cell 3: Load & Prepare Data**
   - Tải BANKING77 dataset (500 samples)
   - Chia train/test

4. **Cell 4-5: Setup Model**
   - Load mistral-7b với Unsloth
   - Setup LoRA

5. **Cell 6-7: Prepare Data & Train**
   - Chuẩn bị training data
   - **Bắt đầu training** (thời gian: ~10-15 phút với GPU)

6. **Cell 8: Save Model**
   - Lưu model checkpoint

7. **Cell 9: Test Inference**
   - Kiểm tra dự đoán trên vài ví dụ

8. **Cell 10: Evaluate**
   - Tính accuracy trên test set

9. **Cell 11: Download Results**
   - Tải model và summary

### ⏱️ Tổng Thời Gian

- **Colab GPU**: ~20-30 phút (bao gồm setup + training)
- **Colab CPU**: ~1-2 giờ (không khuyến nghị)

---

## CÁCH CHẠY TẠI NHÀ (Local Machine)

### Yêu Cầu

- Python 3.8+
- GPU NVIDIA với CUDA (khuyến nghị) hoặc CPU (chậm)
- Ít nhất 12GB RAM (16GB+)

### Bước 1: Clone/Download Project

```bash
cd banking-intent-unsloth
```

### Bước 2: Tạo Virtual Environment

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate      # Mac/Linux
```

### Bước 3: Cài Dependencies

```bash
pip install -r requirements.txt
```

### Bước 4: Chuẩn Bị Dữ Liệu

```bash
python scripts/preprocess_data.py --config configs/train.yaml
```

### Bước 5: Training

```bash
python scripts/train.py --config configs/train.yaml
```

### Bước 6: Inference

```bash
python scripts/inference.py --config configs/inference.yaml --message "Your message here"
```

---

## 📊 Kết Quả Dự Kiến

Sau khi training xong, bạn sẽ có:

- ✅ Model checkpoint (saved_model/)
- ✅ Test accuracy: ~75-85%
- ✅ Label mappings (label_mappings.json)
- ✅ Training summary

---

## 🎥 Video Demonstration

Để làm video demo:

1. Chạy inference.py với vài input examples
2. Ghi lại kết quả
3. Ghi lại accuracy trên test set
4. Upload lên Google Drive
5. Share link trong README.md

---

## 🆘 Troubleshooting

### Problem 1: Out of Memory

**Solution:** Giảm SAMPLE_SIZE trong train.yaml (từ 500 xuống 300)

### Problem 2: GPU Not Detected

**Solution:** Check `torch.cuda.is_available()` trong Colab

### Problem 3: Slow Training

**Solution:** Sử dụng Google Colab thay vì local machine

---

## 📝 Ghi Chú Quan Trọng

- **Colab là BEST OPTION**: Miễn phí, nhanh, không cần cài đặt
- **Lưu model vào Google Drive**: Để có thể download sau
- **Kiểm tra kết quả**: Xem file training_summary.md
- **Inference sau training**: Chạy cell 9 hoặc scripts/inference.py

---

**Bắt đầu ngay! Khuyến nghị dùng Google Colab → Notebook → Run All! 🚀**
