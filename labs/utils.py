import numpy as np


def colourize(label_img):
    """Map an integer label image to RGB. Label 0 stays black."""
    labels = np.asarray(label_img)
    if labels.ndim == 3 and labels.shape[-1] in (3, 4):
        return labels

    labels = np.rint(labels).astype(np.int64)
    if labels.size == 0:
        return np.zeros((*labels.shape, 3), dtype=np.uint8)

    shifted = labels - labels.min()
    palette = np.random.default_rng(0).integers(
        64, 256, size=(int(shifted.max()) + 1, 3), dtype=np.uint8
    )
    palette[0] = 0
    return palette[shifted]
