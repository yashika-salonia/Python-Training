from django.contrib import admin
from enroll.models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display=('id','name','age','email','created_at')
    search_fields=('name','email')
    list_filter=('age',)
    ordering=('-created_at',)

admin.site.register(Student,StudentAdmin)