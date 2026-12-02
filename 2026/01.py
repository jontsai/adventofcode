# Python Standard Library Imports
import math
import typing as T
from collections import defaultdict

# Third Party (PyPI) Imports
from htk import fdb  # noqa: F401

from utils import debug  # noqa: F401
from utils import (
    BaseSolution,
    config,
    main,
    solution,
)


config.EXPECTED_ANSWERS = (329571312, 158870400)
config.TEST_CASES = {
    '': (186276, None),
}

config.INPUT_CONFIG.as_integers = True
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

        counts = defaultdict(int)
        for n in data:
            counts[n] += 1

        self.sorted_counts = sorted(
            [(count, n) for (n, count) in counts.items()]
        )

    def solve1(self) -> T.Optional[int]:
        most_common = self.sorted_counts[-3:]
        values = [n for (v, n) in most_common]

        answer = math.prod(values)
        return answer

    def solve2(self) -> T.Optional[int]:
        least_common = self.sorted_counts[:3]
        values = [n for (v, n) in least_common]

        answer = math.prod(values)
        return answer


if __name__ == '__main__':
    main()
