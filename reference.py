from enum import StrEnum
from math import floor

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
    target_time_seconds: int


def build_actions(target_time_seconds: int):
    target_time_per_weight = target_time_seconds / total_count_weighted
    actions = []
    for reps in reps_per_round:
        for exercise in Exercise:
            action = ActionTimer(
                exercise=exercise,
                reps=reps,
                target_time_seconds=floor(exercise_weights[exercise] * reps * target_time_per_weight),
            )
            actions.append(action)
    return actions


for a in build_actions(20 * 60):
    print(a)
