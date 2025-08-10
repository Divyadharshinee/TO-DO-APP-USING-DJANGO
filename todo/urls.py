from django.urls import path
from todo.views import main,delete_task,update_task

urlpatterns = [
   
   path('', main, name='main'),  # Main view for the todo app
   # You can add more paths for other views if needed 
   path("delete/task/<int:task_id>",delete_task,name="delete_task"),
   path("update/task/<int:task_id>",update_task,name="update_task"),
   
]

