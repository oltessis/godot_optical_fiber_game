import h5py
import matplotlib.pyplot as plt
import numpy as np

with h5py.File("holey_wvg-hz-slice.h5", "r") as f:
    hz = f["hz"][:]

print("Shape:", hz.shape)
print("Min hz:", np.min(hz))
print("Max hz:", np.max(hz))

vmax = np.max(np.abs(hz))

plt.figure(figsize=(10, 5))
plt.imshow(hz, cmap="RdBu", origin="lower", aspect="auto", vmin=-vmax, vmax=vmax)
plt.colorbar(label="Hz Field")
plt.title("Meep Hz Slice")
plt.xlabel("x")
plt.ylabel("y")

plt.tight_layout()
plt.savefig("holey_wvg-hz-slice.png", dpi=300)
