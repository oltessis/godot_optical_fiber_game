import h5py
import matplotlib.pyplot as plt
import numpy as np

with h5py.File("holey_wvg-hz-slice.h5", "r") as f:
    eps = f["hz"][:]

print("Shape:", eps.shape)
print("Min hz:", np.min(eps))
print("Max hz:", np.max(eps))

plt.figure(figsize=(10, 5))
plt.imshow(eps, cmap="gray", origin="lower", aspect="auto")
plt.colorbar(label="Dielectric Constant (eps)")
plt.title("Meep Geometry (eps)")
plt.xlabel("x")
plt.ylabel("y")

plt.tight_layout() 
plt.savefig("holey_wvg-hz-slice.png", dpi=300)
plt.show()
