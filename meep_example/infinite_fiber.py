import meep as mp
import numpy as np
import matplotlib.pyplot as plt

# -------------------------
# Fiber / rod parameters
# -------------------------
resolution = 40          # pixels per unit length
radius = 0.8             # cylinder radius
n_core = 2.1
eps_core = n_core**2

sx = 12                  # simulation cell x size
sy = 12                  # simulation cell y size
dpml = 1.5               # absorbing boundary thickness

cell = mp.Vector3(sx, sy, 0)

# -------------------------
# Geometry: infinite cylinder in 2D
# In 2D, this means a rod extending infinitely in z
# -------------------------
geometry = [
    mp.Cylinder(
        radius=radius,
        material=mp.Medium(epsilon=eps_core),
        center=mp.Vector3(0, 0)
    )
]

# -------------------------
# Boundary layers
# -------------------------
boundary_layers = [mp.PML(dpml)]

# -------------------------
# Broadband source to excite multiple modes
# Slightly off-center to avoid only exciting one symmetry
# -------------------------
fcen = 0.25
df = 0.20

sources = [
    mp.Source(
        src=mp.GaussianSource(fcen, fwidth=df),
        component=mp.Hz,
        center=mp.Vector3(0.2, 0.1)
    )
]

# -------------------------
# Build simulation
# -------------------------
sim = mp.Simulation(
    cell_size=cell,
    geometry=geometry,
    boundary_layers=boundary_layers,
    sources=sources,
    resolution=resolution
)

# -------------------------
# Optional: output dielectric once
# -------------------------
sim.run(mp.at_beginning(mp.output_epsilon),
        mp.after_sources(
            mp.Harminv(mp.Hz, mp.Vector3(0.1, 0.0), fcen, df)
        ),
        until_after_sources=250)

# -------------------------
# Grab field + dielectric arrays
# -------------------------
hz = sim.get_array(center=mp.Vector3(),
                   size=cell,
                   component=mp.Hz)

eps = sim.get_array(center=mp.Vector3(),
                    size=cell,
                    component=mp.Dielectric)

# -------------------------
# Build coordinate axes for plotting
# -------------------------
nx, ny = hz.shape
x = np.linspace(-sx/2, sx/2, nx)
y = np.linspace(-sy/2, sy/2, ny)

# -------------------------
# Plot field
# -------------------------
plt.figure(figsize=(8, 6))

plt.imshow(
    hz.T,
    interpolation='spline36',
    cmap='RdBu',
    origin='lower',
    extent=[-sx/2, sx/2, -sy/2, sy/2]
)

# Overlay dielectric contour (fiber boundary)
plt.contour(
    x, y, eps.T,
    levels=[1.5],   # boundary-ish contour
    colors='black',
    linewidths=1.0
)

plt.colorbar(label='Hz field')
plt.xlabel("x")
plt.ylabel("y")
plt.title("Mode-like field of infinite dielectric cylinder (Meep)")
plt.tight_layout()
plt.show()
