from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="ПІБ")
    group_name = models.CharField(max_length=50, verbose_name="Група")
    math_grade = models.IntegerField(default=0, verbose_name="Математика")
    python_grade = models.IntegerField(default=0, verbose_name="Python")
    go_grade = models.IntegerField(default=0, verbose_name="Go")
    photo = models.ImageField(upload_to='student_photos/', null=True, blank=True)
    email = models.EmailField(unique=True, null=True)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.full_name