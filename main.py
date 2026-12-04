
"""
Created on Tue Nov 10 19:00:26 2020
@author: Tomer Himi

"""
import sys
import numpy as np
from scipy.io import wavfile

def train(sample, centroids, new_centroids):
    """Function for K-Means implementation on a WAV file.
    param: sample: audio samples
    param: centroids: ndarray of the given centroids
    param: new_centroids: ndarray of updated centroids
    return: flag for checking convergence
    rtype: bool
    """
    distances = np.zeros((sample.shape[0], centroids.shape[0]))
    for i in range(centroids.shape[0]):
        distances[:, i] = np.linalg.norm(sample - new_centroids[i], axis=1)
    clusters = np.argmin(distances, axis=1)
    old_centroids = np.copy(new_centroids)

    for i in range(centroids.shape[0]):
        temp_cluster = sample[clusters == i]
        if temp_cluster.shape[0] > 0:
            new_centroids[i] = np.round(np.mean(temp_cluster, axis=0))
        else:
            new_centroids[i] = old_centroids[i]
    return np.linalg.norm(new_centroids - old_centroids) == 0


def main():
    sample, centroids, output_path = sys.argv[1], sys.argv[2], sys.argv[3]
    _, y = wavfile.read(sample)
    centroids = np.loadtxt(centroids)
    iterations = 0
    converge = False
    new_centroids = np.copy(centroids)
    with open(output_path, "w") as output_file:
        while iterations < 30 and not converge:
            converge = train(y, centroids, new_centroids)
            iterations += 1
            output_file.write(
                f"[iter {iterations-1}]:{','.join([str(i) for i in new_centroids])}\n"
            )
            print(
                f"[iter {iterations-1}]:{','.join([str(i) for i in new_centroids])}"
            )

if __name__ == "__main__":
    main()
