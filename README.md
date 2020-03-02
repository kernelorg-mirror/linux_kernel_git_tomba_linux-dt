# DT Overlays

This is a work-in-progress repository for DT overlays.

The makefile does two things:

- Compiles a specified set of dts files with symbols enabled, taken from the kernel source tree
- Compiles DT overlays in this repository

Output path can be given the same way as when building the kernel, with O=dir

ARCH variable can be used to build a single arch instead of all, e.g. ARCH=arm64

