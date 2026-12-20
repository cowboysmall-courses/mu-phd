
from typing import List, Tuple

from scipy import stats

import numpy as np


def construct_kde(data: List[float]) -> Tuple[List, List]:
    x = np.linspace(min(data), max(data), 1000).tolist()
    y = stats.gaussian_kde(data)(x)
    return x, y
