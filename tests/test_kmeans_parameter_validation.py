import numpy as np
import pytest

from src.dip.module5_segmentation import kmeans_segmentation


@pytest.fixture
def image():
    return np.array(
        [
            [0, 0, 10, 10],
            [0, 5, 10, 15],
            [200, 205, 250, 255],
            [205, 210, 250, 255],
        ],
        dtype=np.uint8,
    )


@pytest.mark.parametrize("max_iter", [0, -1, 1.5, True])
def test_kmeans_rejects_invalid_iteration_counts(image, max_iter):
    with pytest.raises(ValueError, match="max_iter must be a positive integer"):
        kmeans_segmentation(image, clusters=2, max_iter=max_iter)


@pytest.mark.parametrize("clusters", [0, 1, -2, 2.5, True])
def test_kmeans_rejects_invalid_cluster_counts(image, clusters):
    with pytest.raises(ValueError, match="clusters must be an integer of at least 2"):
        kmeans_segmentation(image, clusters=clusters)


def test_kmeans_accepts_numpy_integer_parameters(image):
    labels, segmented = kmeans_segmentation(
        image,
        clusters=np.int64(2),
        max_iter=np.int64(5),
    )

    assert labels.shape == image.shape
    assert segmented.shape == image.shape
    assert len(np.unique(labels)) <= 2
