# K-Means Clustering

## Overview

An implementation of the K-Means clustering algorithm from scratch using Python and NumPy, applied to audio data stored in WAV files.
The project explores centroid initialization, iterative cluster assignment, and centroid updates until convergence.

## Methodology

- Loading audio samples from WAV files using SciPy.
- Initializing centroids using unique data points selected from the dataset.
- Implementing Euclidean distance calculations to assign each sample to its nearest centroid.
- Updating centroids by calculating the mean of the samples assigned to each cluster.
- Iterating until convergence or a maximum of 30 iterations.
- Experimenting with different numbers of clusters.
- Saving centroid values at each iteration to track the clustering process.
