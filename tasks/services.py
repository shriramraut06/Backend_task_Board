from .models import Task
from .rules import (
    check_high_priority_rule,
    check_lock_rule,
    check_odd_even_rule,
    hidden_rule
)
import random

def get_cryptic_hint():
    return random.choice([
        "The stars are not aligned...",
        "Time resists your command...",
        "This task whispers: not yet...",
        "Fate denies completion..."
    ])


def create_task(data):
    lock_time = check_lock_rule()

    task = Task.objects.create(
        title=data['title'],
        priority=data['priority'],
        estimated_time=data['estimated_time'],
        locked_until=lock_time
    )
    return task


def complete_task(task):
    from django.utils.timezone import now

    if task.completed:
        return {"error": "Task already completed"}, 400

    if task.locked_until and now() < task.locked_until:
        return {"error": "Task is locked"}, 400

    if not check_high_priority_rule(task):
        return {"error": "Tasks should not be completed in the Alternate priority"}, 400

    if not check_odd_even_rule(task):
        return {"error": "Time constraint failed"}, 400

    if not hidden_rule():
        return {"hint": get_cryptic_hint()}, 400

    task.completed = True
    task.save()

    return {"message": "Task completed"}