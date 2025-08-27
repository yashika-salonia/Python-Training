from django.db import models

# table creation
class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField(unique=True)
    created_at=models.DateTimeField(auto_now_add=True)

    # how to record shows in Djando admin
    def __str__(self):
        return self.name