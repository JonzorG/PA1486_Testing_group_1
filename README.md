# Testing Pickle (PA1486)
This repo is a reproducible test suite that will investigate the stability and correctness of Python's `pickle` serialization format.

## Research Question
*Does the exact same input always produce the exact same (serialized) output?*

Inputs and outputs are defined as identical only when they are **hash-identical**.

## Areas Tested
* Different operating systems
* Different Python versions (same pickle protocol)
* Floating-point accuracy
* Recursive data structures
* Other sources of variation

## how to run the Tests
