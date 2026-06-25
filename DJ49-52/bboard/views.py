from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User

from .models import Task
from .serializers import TaskSerializer, UserSerializer

# === 1. КОНТРОЛЛЕРЫ ДЛЯ ПРИЛОЖЕНИЯ «ЛИСТ ЗАДАЧ» ===

@api_view(['GET', 'POST'])
def task_list(request):
    """Получение всех задач или создание новой"""
    if request.method == 'GET':
        tasks = Task.objects.all().order_by('-created_at')
        serializer = TaskSerializer(tasks, many=True) # many=True указывает, что передается список объектов
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def task_detail(request, pk):
    """Просмотр, изменение или удаление отдельной задачи по её id (pk)"""
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response({'detail': 'Задача не найдена'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = TaskSerializer(task)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = TaskSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        task.delete()
        return Response({'detail': 'Задача успешно удалена'}, status=status.HTTP_204_NO_CONTENT)


# === 2. ЛОГИКА ДЛЯ ВЫДАЧИ МАССИВА ПОЛЬЗОВАТЕЛЕЙ ===

@api_view(['GET'])
def user_list(request):
    """Возвращает массив (список) всех зарегистрированных пользователей"""
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data) # DRF автоматически преобразует это в JSON-массив