import numpy as np
np.random.seed(42)
X = np.random.rand(4, 3)

Wq = np.random.rand(3, 3)
Wk = np.random.rand(3, 3)
Wv = np.random.rand(3, 3)
Q = X @ Wq
K = X @ Wk
V = X @ Wv

d = Q.shape[1]
scores = Q @ K.T / np.sqrt(d)

def softmax(x):
    x = x - np.max(x, axis=1, keepdims=True)
    exp_x = np.exp(x)
    return exp_x / np.sum(exp_x, axis=1, keepdims=True)

attention_weights = softmax(scores)
output = attention_weights @ V
print("TASK 3 - SINGLE-HEAD SELF-ATTENTION")
print("=" * 45)
print("\nAttention Weights (4x4):")
print(np.round(attention_weights, 4))
print("\nRow Sums:")
print(np.sum(attention_weights, axis=1))
print("\nAttention Output:")
print(np.round(output, 4))

assert np.allclose(np.sum(attention_weights, axis=1), 1.0)
print("\nVerification: Every row sums to 1.0")

