"""Screenshot-only wall features with four untouched native RGB chips."""

from dataclasses import dataclass

import cv2
import numpy as np

from training.visible_block_reader_data import SIZE


CHIP = SIZE // 2
QUARTERS = ((.25, .25), (.75, .25), (.25, .75), (.75, .75))


@dataclass(frozen=True)
class WallFeatures:
    image: np.ndarray
    lo: np.ndarray
    span: np.ndarray
    native_origins: tuple[tuple[int, int], ...]


def _context(rgb, mask):
    color = cv2.resize(rgb, (SIZE, SIZE), interpolation=cv2.INTER_AREA)
    support = cv2.resize(mask.astype(np.uint8) * 255, (SIZE, SIZE), interpolation=cv2.INTER_AREA)
    return np.dstack((color, support))


def prepare_wall(rgb, mask):
    """Keep the half-open crop in image-edge coordinates used by grid labels."""
    if rgb.ndim != 3 or rgb.shape[2] != 3 or rgb.dtype != np.uint8 or mask.shape != rgb.shape[:2]:
        raise ValueError("Expected native RGB and its same-size screenshot-derived support mask")
    mask = np.asarray(mask, dtype=bool)
    rows, columns = np.nonzero(mask)
    if len(columns) < 128:
        return None
    lo = np.array([columns.min(), rows.min()])
    hi = np.array([columns.max() + 1, rows.max() + 1])
    span = hi - lo
    if span.min() < 4:
        return None
    x, y = lo
    right, bottom = hi

    sampled_x = columns[::8]
    sampled_y = rows[::8]
    offsets = np.arange(CHIP)
    chips, origins = [], []
    for fraction in QUARTERS:
        query = lo + fraction * span
        index = np.argmin((sampled_x + .5 - query[0])**2 + (sampled_y + .5 - query[1])**2)
        cx, cy = int(sampled_x[index]), int(sampled_y[index])
        origin = (cx - CHIP // 2, cy - CHIP // 2)
        origins.append(origin)
        # Pixel indices are integral even for an even-sized chip. Only values
        # outside the native frame are padded, by repeating its nearest edge.
        xx = np.clip(origin[0] + offsets, 0, rgb.shape[1] - 1)
        yy = np.clip(origin[1] + offsets, 0, rgb.shape[0] - 1)
        chips.append(rgb[yy[:, None], xx[None, :]])
    detail = np.vstack((np.hstack(chips[:2]), np.hstack(chips[2:])))
    image = np.concatenate((_context(rgb, mask), _context(rgb[y:bottom, x:right], mask[y:bottom, x:right]),
                            detail), axis=2)
    return WallFeatures(image, lo, span, tuple(origins))


def tensor_inputs(rgb, mask):
    wall = prepare_wall(rgb, mask)
    return None if wall is None else (wall.image, wall.lo, wall.span)
