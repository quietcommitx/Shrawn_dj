from django.db import models

# Create your models here.
# Todolist
# - title         STRING
# - description   STRING
# - completed     BOOLEAN
# - finish_by     DATE/TIME

class Todolist(models.Model):
   title = models.CharField(max_length=50)
   description = models.TextField(null=True, blank=True)
   completed = models.BooleanField(default=False, null=True, blank=True)
   
   def __str__(self):
      return f"{self.title} - {self.completed}"

# models(class define) -> migration file create(py manage.py makemigrations ) -> migrate(py manage.py migrate)