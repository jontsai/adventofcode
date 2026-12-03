# Python Standard Library Imports
import copy
import heapq
import math
import re
import typing as T
from collections import (
    defaultdict,
    deque,
)
from dataclasses import (
    dataclass,
    field,
)
from functools import (
    cache,
    lru_cache,
)
from itertools import (
    combinations,
    permutations,
    product,
)
from operator import (
    add,
    mul,
)

# Third Party (PyPI) Imports
from htk import fdb  # noqa: F401

from utils import debug  # noqa: F401
from utils import (
    RE,
    BaseSolution,
    config,
    main,
    solution,
)


config.EXPECTED_ANSWERS = (359, None)
config.TEST_CASES = {
    '': (1, None),
    'b': (2, None),
    'c': (5, None),
    'd': (30, None),
    'e': (5, 6),
    'f': (1, 5),
    'g': (91, 196),
}

config.INPUT_CONFIG.as_integers = False
config.INPUT_CONFIG.as_comma_separated_integers = False
config.INPUT_CONFIG.as_json = False
config.INPUT_CONFIG.as_groups = False
config.INPUT_CONFIG.strip_lines = True
config.INPUT_CONFIG.as_oneline = False
config.INPUT_CONFIG.as_coordinates = False
config.INPUT_CONFIG.coordinate_delimeter = None
config.INPUT_CONFIG.as_table = False
config.INPUT_CONFIG.row_func = None
config.INPUT_CONFIG.cell_func = None


@solution
class Solution(BaseSolution):
    def process_data(self):
        data = self.data

        self.grid = set()
        self.M = len(data)
        self.N = len(data[0])

        for m, row in enumerate(data):
            for n, col in enumerate(row):
                if col == '#':
                    coord = (m, n)
                    self.grid.add(coord)

    def is_square(self, m: int, n: int, size: int) -> bool:
        """Determines whether there is a square of `size` dimensions
        at `(m, n)` as the upper-left coordinate
        """
        offset = size - 1
        coords = (
            (m, n),
            (m, n + offset),
            (m + offset, n),
            (m + offset, n + offset),
        )
        result = all(coord in self.grid for coord in coords)
        return result

    def solve1(self) -> T.Optional[int]:
        max_size = min(self.M, self.N)

        num_squares = 0

        for size in range(2, max_size + 1):
            for m in range(self.M + 1 - size):
                for n in range(self.N + 1 - size):
                    if self.is_square(m, n, size):
                        num_squares += 1

        answer = num_squares
        return answer

    def solve2(self) -> T.Optional[int]:
        #
        # TODO: FILL THIS IN
        #
        answer = None
        return answer


if __name__ == '__main__':
    main()
