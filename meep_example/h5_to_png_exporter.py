import h5py
import numpy as np
import matplotlib.pyplot as plt
import os

input_file = "holey_wvg-hz-slice.h5"
dataset_name = "hz"   # or "ez", "hz", etc.
output_dir = "slices"

os.makedirs(output_dir, exist_ok=True)

with h5py.File(input_file, "r") as f:
    data = f[dataset_name][:].astype(np.float32)

print("Shape:", data.shape)

# normalize for display
vmin = np.min(data)
vmax = np.max(data)

if vmax == vmin:
    vmax = vmin + 1e-6

for z in range(data.shape[0]):
    slice_2d = data[z]

    norm = (slice_2d - vmin) / (vmax - vmin)
    norm = np.clip(norm, 0, 1)

    plt.imsave(
        os.path.join(output_dir, f"slice_{z:03d}.png"),
        norm,
        cmap="gray"
    )

print("Done.")
