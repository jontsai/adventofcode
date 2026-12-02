# Python Standard Library Imports
import copy
import typing as T
from collections import defaultdict
from functools import lru_cache

# Third Party (PyPI) Imports
from htk import fdb  # noqa: F401

from utils import debug  # noqa: F401
from utils import (
    BaseSolution,
    config,
    main,
    solution,
)


config.EXPECTED_ANSWERS = (3865, 6271)
config.TEST_CASES = {
    '': (11, 31),
    'b': (30, 31),
    'c': (35, 35),
    'd': (21, 33),
    'e': (37, 55),
    'f': (23, 103),
}

config.INPUT_CONFIG.as_integers = False
config.INPUT_CONFIG.as_comma_separated_integers = False
config.INPUT_CONFIG.as_json = False
config.INPUT_CONFIG.as_groups = False
config.INPUT_CONFIG.strip_lines = True
config.INPUT_CONFIG.as_oneline = True
config.INPUT_CONFIG.as_coordinates = False
config.INPUT_CONFIG.coordinate_delimeter = None
config.INPUT_CONFIG.as_table = False
config.INPUT_CONFIG.row_func = None
config.INPUT_CONFIG.cell_func = None


@solution
class Solution(BaseSolution):
    WAYPOINTS = 'roygbv'

    def process_data(self):
        self.LENGTH = len(Solution.WAYPOINTS)
        self.program = self.data

    def reset(self):
        self.position = 0
        self.distance = 0

    def advance(self):
        self.position += 1
        self.distance += 1

        if self.position == self.LENGTH:
            self.position = 0
        else:
            pass

    @lru_cache
    def calc_distance(self, w1, w2):
        search = Solution.WAYPOINTS * 2  #  'roygbvroygbv'
        a = search.index(w1)
        b_index_fn = 'rindex' if w2 == w1 else 'index'
        b = getattr(search, b_index_fn)(w2)
        d = b - a
        return d

    def solve1(self) -> T.Optional[int]:
        self.reset()

        for waypoint in self.program:
            if Solution.WAYPOINTS[self.position] == waypoint:
                # advance to the next waypoint
                self.advance()

            while Solution.WAYPOINTS[self.position] != waypoint:
                self.advance()

        answer = self.distance
        return answer

    def solve2(self) -> T.Optional[int]:
        # rearrange program for max distance traveled

        prev = 'r'
        new_prog = []

        waypoints_counts = defaultdict(int)
        for waypoint in self.program:
            waypoints_counts[waypoint] += 1

        remaining = set(waypoints_counts.keys())

        while remaining:
            distances = [
                (self.calc_distance(prev, waypoint), waypoint)
                for waypoint in remaining
            ]
            fdb(distances)
            w = sorted(distances, reverse=True)[0][1]
            new_prog.append(w * waypoints_counts[w])
            remaining.remove(w)

        self.program = ''.join(new_prog)

        self.reset()
        answer = self.solve1()
        return answer


if __name__ == '__main__':
    main()
