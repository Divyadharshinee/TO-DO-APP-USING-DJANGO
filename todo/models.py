from django.db import models

# Create your models here.

class Todo(models.Model):
    task_name = models.CharField(max_length=120,null=False,blank=False)
    task_description = models.CharField(max_length=120,null=True,blank=True)
    Priority= models.CharField(max_length=50,null=True,blank=True)
    Due_Date= models.CharField(max_length=50,null=True,blank=True)

    def __str__(self):
        return f"{self.task_name} - {self.id}"