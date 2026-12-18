# Lesson 1 · NumPy arrays: do math on a whole list at once.
# Every AI library (pandas, scikit-learn, PyTorch) is built on this idea.
#
#     python3 chapter-08-pandas-and-numpy/stage-1-local/01_numpy_arrays.py
import numpy as np            # "np" is the nickname everyone uses

amounts = np.array([68.97, 227.64, 52.12, 415.22, 129.45])

print(amounts * 100)          # every item times 100. No loop needed!
print(amounts > 100)          # every item asked a question -> an array of True/False
print(amounts[amounts > 100]) # keep only the items where the answer was True
print(amounts.mean(), amounts.max(), amounts.shape)   # average, biggest, size

# Real AI math: squash numbers with a log so huge amounts don't dominate.
print(np.log1p(amounts).round(2))
