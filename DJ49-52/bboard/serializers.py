from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task

# Сериализатор для Листа задач
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__' # Выведет id, title, completed, created_at

# Сериализатор для Пользователей
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'is_staff']