# Python Standard Library Imports
import copy
import heapq
import math
import re
import typing as T
from collections import defaultdict
from dataclasses import (
    dataclass,
    field,
)
from functools import cached_property

from utils import (
    RE,
    BaseSolution,
    InputConfig,
    config,
    debug,
    main,
    solution,
)


config.EXPECTED_ANSWERS = (1418, 4114)
config.TEST_CASES = {
    '': (33, None),
}


@solution
class Solution(BaseSolution):
    def process_data(self):
        data = self.data
        self.mining_operation = MiningOperation(data)

    def solve1(self):
        answer = sum(
            [
                mining_operation.get_quality(blueprint)
                for blueprint in self.mining_operation.blueprints
            ]
        )
        return answer

    def solve2(self):
        #
        # TODO: FILL THIS IN
        #
        answer = None
        return answer


class MiningOperation:
    TIME_LIMIT = 24

    @dataclass
    class Inventory:
        ore: int = 0
        clay: int = 0
        obsidian: int = 0
        geodes: int = 0
        ore_robots: int = 0
        clay_robots: int = 0
        obsidian_robots: int = 0
        geode_robots: int = 0

    @dataclass
    class Cost:
        REGEX = re.compile(
            r'^Each \w+ robot costs +(?:(?P<ore>\d+) ore)?( and )?(?:(?P<clay>\d+) clay)?( and )?(?:(?P<obsidian>\d+) obsidian)?$'
        )

        ore: int = 0
        clay: int = 0
        obsidian: int = 0

        @classmethod
        def from_raw(cls, raw_cost):
            print(raw_cost)
            if RE.match(cls.REGEX, raw_cost):
                keys = ['ore', 'clay', 'obsidian']
                values = [int(RE.m.group(key) or 0) for key in keys]
                cost = cls(*values)
                return cost
            else:
                raise Exception(f'Bad cost format: {raw_cost}')

    @dataclass
    class Blueprint:
        num: int
        ore_robot_cost: 'MiningOperation.Cost'
        clay_robot_cost: 'MiningOperation.Cost'
        obsidian_robot_cost: 'MiningOperation.Cost'
        geode_robot_cost: 'MiningOperation.Cost'

    def __init__(self, data):
        Blueprint = self.__class__.Blueprint
        Cost = self.__class__.Cost

        self.blueprints = [
            Blueprint(
                i,
                *[
                    Cost.from_raw(raw_cost.strip())
                    for raw_cost in raw_blueprint.split(':')[1]
                    .strip()
                    .split('.')
                    if raw_cost
                ],
            )
            for i, raw_blueprint in enumerate(data, 1)
        ]

    def get_quality(self, blueprint):
        return blueprint.num * self.max_geodes_opened(blueprint)

    def max_geodes_opened(self, blueprint):
        return 1


if __name__ == '__main__':
    main()
