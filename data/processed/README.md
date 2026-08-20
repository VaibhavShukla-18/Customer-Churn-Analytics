# Processed Data

This directory contains datasets generated after preprocessing and feature transformation.

## Purpose

The processed-data layer is kept separate from the raw dataset so that the original source data remains unchanged.

Typical preprocessing operations include:

- Data type correction
- Missing-value handling
- Numerical feature scaling
- Categorical feature encoding
- Target preparation
- Feature transformation

## Current Status

The project primarily performs preprocessing through the reusable pipeline in:

```text
src/preprocessing.py