# Task 3 – Transformer Concepts in Code

## 1. Objective

The objective of this task is to understand Transformer concepts through practical Python implementations using NumPy and Hugging Face.

## 2. Single-Head Self-Attention

- Implemented Query (Q), Key (K) and Value (V) matrices using NumPy.
- Calculated attention scores using Q × K transpose divided by the square root of the dimension.
- Applied row-wise softmax.
- Generated a 4 × 4 attention matrix.
- Verified that every row sums to 1.0.

## 3. Multi-Head Attention

- Implemented two separate attention heads.
- Calculated attention weights for both heads.
- Concatenated the outputs of both heads.
- Applied an output projection.
- Final output shape: (4, 4).

## 4. Sinusoidal Positional Encoding

- Implemented sinusoidal positional encoding using NumPy.
- Used 10 positions and 8 dimensions.
- Generated a positional encoding matrix of shape (10, 8).
- Saved the heatmap as task3_positional_encoding.png.

## 5. Hugging Face Models

### BERT Fill-Mask

- Used the pretrained bert-base-uncased model.
- Input: Artificial intelligence is a [MASK] technology.
- Top prediction: new.
- Prediction score: 0.3918.

### GPT-2 Text Generation

- Used the pretrained GPT-2 model.
- Provided an artificial intelligence prompt.
- Successfully generated additional text using GPT-2.

## 6. Transformer Concepts

1. Encoder-only models like BERT understand text using both left and right context.
2. They are mainly used for classification and fill-mask tasks.
3. Decoder-only models like GPT-2 generate text one token at a time.
4. They are mainly used for text generation and language modelling.
5. Transformers replaced many RNN-based approaches because they support parallel processing during training and capture long-range relationships through attention.
6. They can train efficiently on modern hardware, although they require significant memory and computing resources.

## 7. Conclusion

Through this task, I learned how self-attention, multi-head attention and positional encoding work. I also implemented BERT fill-mask and GPT-2 text generation using Hugging Face. These practical exercises helped me understand the basic architecture and working principles of Transformer models.