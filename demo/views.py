from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Todolist
# Create your views here.

# def home(request):
#    people = [
#       {
#          "name":"Ram",
#          "age": 50, 
#          "address": "Kathmandu"
#       },
#       {
#          "name":"Sita",
#          "age": 60, 
#          "address": "BKT"
#       },
#       {
#          "name":"Hari",
#          "age": 30, 
#          "address": "Butwal"
#       },
#       {
#          "name":"Gopal",
#          "age": 15, 
#          "address": "Butwal"
#       },
#       {
#                "name":"Dia",
#                "age": 13, 
#                "address": "ktm"
#             }
#    ]
#    context = {
#       "title" : "HOMEPAGE",
#       "h1" : "Welcome to home page.",
#       "p": "paragraphs",
#       "people": people
#    }
#    # return HttpResponse("This is the home page of the demo app.")
#    return render(request, 'home.html', context)


# def index(request):
#    context = {
#       "title" : "INDEX PAGE",
#       "h1" : "Welcome to index page.",
#    }
#    return render(request, 'index.html', context)

# about_us, contact_us, introduction, index 
# create function and url

def todolist(request):
   tasks = Todolist.objects.all()
   total = tasks.count()
   completed = Todolist.objects.filter(completed= True).count()
   incompleted = Todolist.objects.filter(completed= False).count()
   context = {
      'title': 'List of Tasks',
      'total': total,
      'completed':completed,
      'incomplete':incompleted,
      'tasks': tasks
   }
   return render(request, 'task.html', context)

def task_create(request):
   if request.method == 'POST':
      title = request.POST.get('title')
      ip_description = request.POST.get('description')
      if title == '' or ip_description == '':
         context = {
            "error": "Empty field. Data required."
         }
         return render(request, 'create.html', context)
      Todolist.objects.create(title = title, description = ip_description)
      return redirect('/tasks/')
   return render(request, 'create.html')


# {
#    "key" : "user input value"
# }

# a = {
#    "title" : "testing",
#    "description" : "testing description"
# }

# a['age']        # program end 
# a.get('age')      # graceful handliing of invalid keys