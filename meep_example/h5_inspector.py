import h5py

with h5py.File("holey_wvg-hz-slice.h5", "r") as f:
    print("Keys:", list(f.keys()))
    for key in f.keys():
        print(key, f[key].shape, f[key].dtype)
