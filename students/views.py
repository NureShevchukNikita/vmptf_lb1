import csv
import io
import json
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Avg
from .models import Student


def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/list.html', {'students': students})


def import_students(request):
    if request.method == 'POST' and request.FILES.get('csv_file'):
        csv_file = request.FILES['csv_file']
        data_set = csv_file.read().decode('UTF-8')
        io_string = io.StringIO(data_set)
        next(io_string)

        for row in csv.reader(io_string, delimiter=','):
            if len(row) < 7:
                continue

            Student.objects.update_or_create(
                email=row[5],
                defaults={
                    'full_name': row[0],
                    'group_name': row[1],
                    'math_grade': int(row[2]),
                    'python_grade': int(row[3]),
                    'go_grade': int(row[4]),
                    'phone': row[6],
                }
            )
        messages.success(request, "Дані успішно імпортовано!")
        return redirect('student_list')
    return render(request, 'students/import.html')


def student_report(request):
    stats = Student.objects.values('group_name').annotate(
        avg_python=Avg('python_grade'),
        avg_math=Avg('math_grade'),
        avg_go=Avg('go_grade')
    )

    context = {
        'labels': json.dumps([s['group_name'] for s in stats]),
        'python_data': json.dumps([float(s['avg_python']) for s in stats]),
        'math_data': json.dumps([float(s['avg_math']) for s in stats]),
        'go_data': json.dumps([float(s['avg_go']) for s in stats]),
    }
    return render(request, 'students/report.html', context)