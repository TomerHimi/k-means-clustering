# K-Means Clustering

## Overview

An implementation of the K-Means clustering algorithm from scratch using Python and NumPy, applied to audio data stored in WAV files. The project explores iterative cluster assignment and centroid updates until convergence.

## Methodology

- Loading audio samples from WAV files using SciPy and initial centroids from an external file.
- Assigning samples to their nearest centroids using Euclidean distance.
- Updating centroids using the mean of assigned samples, while retaining previous centroids for empty clusters.
- Repeating cluster assignment and centroid updates until convergence or a maximum of 30 iterations.
- Evaluating different cluster counts (K=2, 4, 8, 16).
- Saving centroid values at each iteration to track the clustering process.
