import numpy as np

data = np.arange(24)

batched_data = data.reshape(4, 3, 2)

final_data = batched_data.transpose(0, 2, 1)

print("Final shape:", final_data.shape)
print("\nFinal array:")
print(final_data)
  