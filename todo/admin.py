from django.contrib import admin
from todo.models import Todo
# Register your models here.


@admin.register(Todo)
class TaskAdmin(admin.ModelAdmin):
     list_display =("id","task_name","task_description","Priority","Due_Date")

