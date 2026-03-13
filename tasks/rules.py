from datetime import timedelta
from django.utils.timezone import now
import random
from .models import Task

def check_high_priority_rule(task):
    if task.priority == "High":
        return Task.objects.filter(priority="Low", completed=True).exists()
    return True


def check_lock_rule():
    recent = Task.objects.filter(created_at__gte=now() - timedelta(minutes=2))
    if recent.count() >= 3:
        return now() + timedelta(minutes=5)
    return None


def check_odd_even_rule(task):
    minute = task.created_at.minute

    if minute % 2 != 0:
        elapsed = (now() - task.created_at).seconds / 60
        return elapsed <= task.estimated_time
    return True


def hidden_rule():
    return random.choice([True, True, False])