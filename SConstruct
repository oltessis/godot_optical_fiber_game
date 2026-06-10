#!/usr/bin/env python
import os

env = SConscript("godot-cpp/SConstruct")

env.Append(CPPPATH=["."])

sources = [
    "cylinder_params.cpp",
    "register_types.cpp",
]

library = env.SharedLibrary(
    target="bin/libmy_extension",
    source=sources,
)

Default(library)
