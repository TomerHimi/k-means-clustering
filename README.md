# K-Means Clustering

## Overview

An implementation of the K-Means clustering algorithm from scratch using NumPy and SciPy for loading audio data from WAV files. The project explores iterative cluster assignment and centroid updates until convergence.

## Methodology

- Loading audio samples from WAV files and initial centroids from an external file.
- Assigning samples to their nearest centroids using Euclidean distance.
- Updating centroids using the mean of assigned samples, while retaining previous centroids for empty clusters.
- Repeating cluster assignment and centroid updates until convergence or a maximum of 30 iterations.
- Cost analysis across iterations for K=2, 4, 8, and 16.
- Saving centroid values at each iteration to track the clustering process.

## Usage

Run from the repository root, providing the WAV file and an initial centroids file: `python main.py data/sample.wav data/centroids/cents1.txt`.
Three centroid initialization files are available in `data/centroids/`. Each run generates `output.txt` in the repository root, overwriting any previous output. Example outputs are provided in `outputs/`.
