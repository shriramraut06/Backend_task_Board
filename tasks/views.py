from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializers import TaskSerializer
from .services import create_task, complete_task

VALID_PRIORITIES = ["Low", "Medium", "High"]


@api_view(['POST'])
def add_task(request):
    data = request.data

    if data.get("priority") not in VALID_PRIORITIES:
        return Response(
            {"error": "Priority must be Low, Medium, or High"},
            status=status.HTTP_400_BAD_REQUEST
        )

    task = create_task(data)
    return Response(TaskSerializer(task).data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def get_tasks(request):
    tasks = Task.objects.all().order_by('-created_at')
    return Response(TaskSerializer(tasks, many=True).data)


@api_view(['POST'])
def complete_task_view(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return Response({"error": "Task not found"}, status=404)

    result = complete_task(task)

    if isinstance(result, tuple):
        return Response(result[0], status=result[1])

    return Response(result)