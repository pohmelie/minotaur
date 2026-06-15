import math
from enum import StrEnum

import pytest
from pydantic import BaseModel


class Exercise(StrEnum):
    THRUSTER = "thruster"
    SNATCH_PULL = "snatch_pull"
    HIGH_PULL = "high_pull"
    GORILLA = "gorilla"
    DEAD_LIFT = "dead_lift"

reps_per_round = list(range(10, 0, -1))
exercise_weights = {
    Exercise.THRUSTER: 1,
    Exercise.SNATCH_PULL: 1,
    Exercise.HIGH_PULL: 1,
    Exercise.GORILLA: 1,
    Exercise.DEAD_LIFT: 1,
}
total_count_weighted = 0
for exercise in Exercise:
    for reps in reps_per_round:
        total_count_weighted += exercise_weights[exercise] * reps
print(f"{total_count_weighted = }")

class ActionTimer(BaseModel):
    exercise: Exercise
    reps: int
    target_time_seconds: float


def build_actions(target_time_seconds: int):
    target_time_per_weight = target_time_seconds / total_count_weighted
    actions = []
    for reps in reps_per_round:
        for exercise in Exercise:
            action = ActionTimer(
                exercise=exercise,
                reps=reps,
                target_time_seconds=exercise_weights[exercise] * reps * target_time_per_weight,
            )
            actions.append(action)
    return actions


@pytest.fixture
def actions():
    return build_actions(20 * 60)


def test_sum(actions: list[ActionTimer]):
    total_time = sum(action.target_time_seconds for action in actions)
    assert math.isclose(total_time, 20 * 60, abs_tol=0.1), f"{total_time = }"
