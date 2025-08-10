from django.shortcuts import redirect, render,get_object_or_404
from todo.models import Todo

# Create your views here.



def main(request):
    
    if request.POST:
        task_name = request.POST.get("task_name")
        task_description = request.POST.get("task_description")
        Priority = request.POST.get("Priority")
        Due_Date = request.POST.get("Due_Date")

       # To store data in DB
        task_instance =Todo(

            task_name=task_name,
            task_description=task_description,
            Priority=Priority,
            Due_Date=Due_Date
        )

        task_instance.save()  # Save the instance to the database
        
        return redirect("main")
      
    todo = Todo.objects.all()

    context = {
        "tasks": todo
    }

    return render(request, "main.html", context)  # Render the template with the context
    # to read data from DB(all data from a table)
    
def delete_task(request, task_id):
     
    # To delete data from DB (from particular primary key)
    task_instance = get_object_or_404(Todo, pk=task_id)
    task_instance.delete()
    return redirect("main")

def update_task(request, task_id):
    task_instance =get_object_or_404(Todo, pk=task_id)
    if request.POST:
        # To Edit data from DB (from particular primary key)
        task_instance.task_name=request.POST.get("task_name") or task_instance.task_name
        task_instance.task_description=request.POST.get("task_description") or task_instance.task_description
        task_instance.Priority=request.POST.get("assigned_to") or task_instance.Priority
        task_instance.Due_Date=request.POST.get("Due_Date") or task_instance.Due_Date
        task_instance.save()
        return redirect("main")
    
    context = {
        "task": task_instance
    }
    return render(request, "update.html", context)