# dtype
# Gives the data type of array elements.

# astype()
# Converts array elements into another data type.

import numpy as np

a = np.array([1,2,3])

print(a.dtype)

b = a.astype(float)

print(b.dtype)