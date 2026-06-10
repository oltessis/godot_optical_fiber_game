import meep as mp

# -------------------------
# Basic parameters
# -------------------------
resolution = 40           # pixels / unit
r = 0.8                   # rod radius
eps_core = 2.1**2         # refractive index squared
sx = 12                   # cell width
sy = 12                   # cell height
dpml = 1.5                # PML thickness

cell = mp.Vector3(sx, sy, 0)

# -------------------------
# Geometry: single infinite cylinder (out of plane)
# In 2D Meep, this is a rod in the x-y plane,
# extending infinitely in z.
# -------------------------
geometry = [
    mp.Cylinder(
        radius=r,
        material=mp.Medium(epsilon=eps_core),
        center=mp.Vector3(0, 0)
    )
]

# -------------------------
# Boundary layers
# -------------------------
pml_layers = [mp.PML(dpml)]

# -------------------------
# Source
# A point pulse slightly off-center to excite many modes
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
# Optional symmetry
# If you want to restrict to odd/even classes, add later.
# For first experiments, keep it simple.
# -------------------------
sim = mp.Simulation(
    cell_size=cell,
    geometry=geometry,
    boundary_layers=pml_layers,
    sources=sources,
    resolution=resolution
)

# -------------------------
# Output dielectric map
# -------------------------
sim.run(mp.at_beginning(mp.output_epsilon),
        
        # Harminv analyzes resonant frequencies at a point
        mp.after_sources(
            mp.Harminv(mp.Hz, mp.Vector3(0.1, 0.0), fcen, df)
        ),

        until_after_sources=300)

# -------------------------
# Output one optical cycle of field snapshots
# so you can visualize the mode shape
# -------------------------
sim.run(
    mp.at_every(1/fcen/20, mp.output_hfield_z),
    until=1/fcen
)
