import numpy as np
import matplotlib.pyplot as plt
positions = 10
dimensions = 8
PE = np.zeros((positions, dimensions))

for pos in range(positions):
    for i in range(dimensions):

        if i % 2 == 0:
            PE[pos, i] = np.sin(
                pos / (10000 ** (i / dimensions))
            )
        else:
            PE[pos, i] = np.cos(
                pos / (10000 ** ((i - 1) / dimensions))
            )
print("TASK 3 - POSITIONAL ENCODING")
print("=" * 40)
print("\nPositional Encoding Matrix (10x8):")
print(np.round(PE, 4))
print("\nMatrix Shape:", PE.shape)
plt.figure(figsize=(10, 6))
plt.imshow(PE, cmap="viridis", aspect="auto")
plt.colorbar(label="Encoding Value")
plt.xlabel("Encoding Dimension")
plt.ylabel("Position")
plt.title("Sinusoidal Positional Encoding")
plt.xticks(range(dimensions))
plt.yticks(range(positions))
plt.tight_layout()

plt.savefig("task3_positional_encoding.png")
plt.show()
print("\nPlot saved as task3_positional_encoding.png")
