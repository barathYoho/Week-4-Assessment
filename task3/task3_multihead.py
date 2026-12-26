import numpy as np
np.random.seed(42)

X = np.random.rand(4, 4)
def softmax(x):
    x = x - np.max(x, axis=1, keepdims=True)
    exp_x = np.exp(x)
    return exp_x / np.sum(exp_x, axis=1, keepdims=True)

heads = []
for head in range(2):

    Wq = np.random.rand(4, 2)
    Wk = np.random.rand(4, 2)
    Wv = np.random.rand(4, 2)
    Q = X @ Wq
    K = X @ Wk
    V = X @ Wv

    scores = Q @ K.T / np.sqrt(2)
    attention_weights = softmax(scores)
    head_output = attention_weights @ V
    heads.append(head_output)

    print(f"\nHead {head + 1} Attention Matrix:")
    print(np.round(attention_weights, 4))
concatenated = np.concatenate(heads, axis=1)
Wo = np.random.rand(4, 4)
final_output = concatenated @ Wo
print("\nTASK 3 - MULTI-HEAD ATTENTION")
print("=" * 40)
print("\nConcatenated Output:")
print(np.round(concatenated, 4))
print("\nFinal Output After Projection:")
print(np.round(final_output, 4))
print("\nOutput Shape:", final_output.shape)


