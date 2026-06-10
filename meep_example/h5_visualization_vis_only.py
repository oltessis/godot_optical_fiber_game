import h5py
import matplotlib.pyplot as plt
import numpy as np

with h5py.File("holey_wvg-hz-slice.h5", "r") as f:
    hz = f["hz"][:]

vmax = np.max(np.abs(hz))

plt.imsave(
    "holey_wvg-hz-slice_clean.png",
    hz,
    cmap="RdBu",
    vmin=-vmax,
    vmax=vmax,
    origin="lower"
)
