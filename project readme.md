# 📝 Text Generation Model

This project implements a character-level Recurrent Neural Network (RNN) using LSTM layers to generate text. It learns the structure and patterns of a given corpus and generates new text in a similar style.

---

## 📌 Project Overview

The goal is to build a text generation model capable of producing coherent and stylistically consistent text. The model is trained on a character-by-character basis, allowing it to learn linguistic patterns, grammar, and vocabulary directly from raw text data.

### 🔧 Key Features:
- Character-level LSTM-based text generator
- Configurable training and sampling parameters
- Checkpointing for model saving and continuation
- Visualization of training loss over epochs

---

## 📂 Project Structure

- `data/` – Input text corpus and character mappings
- `models/` – Saved model checkpoints
- `utils/` – Helper functions and preprocessing scripts
- `train.py` – Model training script
- `generate.py` – Script for generating text from trained model

---

## 🧰 Libraries & Dependencies

The project uses the following Python libraries:

- `numpy` – Array and numerical operations  
- `tensorflow` / `keras` – Deep learning framework for building RNN  
- `matplotlib` – Plotting training metrics  
- `pickle` – Saving character-to-index mappings  
- `os`, `sys` – File and environment handling  
- `random`, `time` – Sampling and tracking performance  

---

## 🚀 Getting Started

1. **Install Dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

2. **Prepare Dataset:**

    Place your input `.txt` file inside the `data/` directory.

3. **Train the Model:**

    ```bash
    python train.py
    ```

4. **Generate Text:**

    ```bash
    python generate.py
    ```

---

## 📈 Output

The model generates new sequences of text based on a starting seed. Output examples and training loss visualizations will be stored in respective folders.

---

## 🤝 Contributing

Team collaboration is welcome! Feel free to fork, branch, and merge improvements.

---

## 📬 Contact

For queries or collaboration, reach out to the project maintainer or open an issue.

---

