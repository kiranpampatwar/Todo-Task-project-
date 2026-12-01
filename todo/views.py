from django.shortcuts import render
from django.shortcuts import get_object_or_404,render,redirect
from .forms import TodoForm
from .models import Todo
from django.views.decorators.http import require_POST

# Create your views here.
def todo_list(request):
    form=TodoForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save()
        return redirect('todo_list')

    todos=Todo.objects.order_by('is_done','-id')
    return render(request,'todo/todo_list.html',{'form':form,'todos':todos})

@require_POST
def toggle_todo(request,pk):
    todo=get_object_or_404(Todo,pk=pk)
    todo.is_done=not todo.is_done
    todo.save(update_fields=['is_done'])
    return redirect('todo_list')

@require_POST
def delete_todo(request,pk):
    todo=get_object_or_404(Todo,pk=pk)
    todo.delete()
    return redirect('todo_list')
