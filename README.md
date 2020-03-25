# Upstream DT Overlays and TI kernel config fragments

This is a repository for DT overlays and TI kernel config fragments.

## DT Overlays

The makefile does two things:

- Compiles a specified set of dts files with symbols enabled, taken from the kernel source tree
- Compiles DT overlays in this repository

Linux directory can be given with LINUX=dir. If LINUX is undefined, Makefile will look for Linux directory from the current dir or <projectdir>/../linux/

Output path can be given the same way as when building the kernel, with O=dir

ARCH variable can be used to build a single arch instead of all, e.g. ARCH=arm64

## Config fragments

config directory contains defconfig_builder.sh. The Linux directory can be given with -k option. If Linux directory is not given, the script will look for Linux directory from the current dir or <projectdir>/../linux/
