
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Attendance
from django.db.models import Q
from django.core.paginator import Paginator
from django.db.models import Count
import csv
from django.http import HttpResponse
from django.utils import timezone
from django.utils.dateparse import parse_date




def dashboard(request):
    total_students = Student.objects.count()
    total_courses = Student.objects.values('course').distinct().count()

    course_stats = Student.objects.values('course').annotate(
        student_count=Count('id')
    ).order_by('course')
    recent_students = Student.objects.order_by('-id')[:5]
    context = {
        'total_students': total_students,
        'active_students': Student.objects.filter(status=True).count(),
        'inactive_students': Student.objects.filter(status=False).count(),
        'total_courses': total_courses,
        'course_stats': course_stats,
        'recent_students': recent_students,
    }

    return render(request, 'students/dashboard.html', context)






def student_list(request):
    search = request.GET.get('search', '')
    selected_course = request.GET.get('course', '')

    students = Student.objects.all()

    if search:
        students = students.filter(
            Q(name__icontains=search) |
            Q(email__icontains=search) |
            Q(course__icontains=search)
        )

    if selected_course:
        students = students.filter(course=selected_course)

    courses = Student.objects.values_list(
        'course', flat=True
    ).distinct()

    paginator = Paginator(students, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'students/student_list.html', {
        'students': page_obj,
        'page_obj': page_obj,
        'search': search,
        'courses': courses,
        'selected_course': selected_course
    })



def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            mobile=request.POST.get('mobile'),
            course=request.POST.get('course'),
            profile_image=request.FILES.get('profile_image')
        )

        return redirect('student_list')

    return render(request, 'students/add_student.html')


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)

    return render(request, 'students/student_detail.html', {
        'student': student
    })


def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.mobile = request.POST.get('mobile')
        student.course = request.POST.get('course')

        if request.FILES.get('profile_image'):
            student.profile_image = request.FILES.get('profile_image')

        student.save()

        return redirect('student_detail', pk=student.pk)

    return render(request, 'students/edit_student.html', {
        'student': student
    })


def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return redirect('student_detail', pk=pk)
def toggle_student_status(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.status = not student.status
        student.save()

    return redirect('student_detail', pk=student.pk)
def student_id_card(request, pk):
    student = get_object_or_404(Student, pk=pk)

    return render(
        request,
        'students/student_id_card.html',
        {'student': student}
    )
def export_students(request):
    students = Student.objects.all()

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students.csv"'

    writer = csv.writer(response)

    writer.writerow(['Roll Number', 'Name', 'Email', 'Mobile', 'Course'])

    for student in students:
        writer.writerow([
            student.id,
            student.name,
            student.email,
            student.mobile,
            student.course
        ])

    return response


def mark_attendance(request):
    students = Student.objects.all()
    selected_date = parse_date(request.GET.get('date', ''))

    if not selected_date:
        selected_date = timezone.localdate()

    if request.method == 'POST':
        selected_date = parse_date(request.POST.get('date', ''))

        if not selected_date:
            selected_date = timezone.localdate()

        for student in students:
            status = request.POST.get(f'status_{student.id}')

            if status in ['Present', 'Absent']:
                Attendance.objects.update_or_create(
                    student=student,
                    date=selected_date,
                    defaults={'status': status}
                )

        return redirect(f'/attendance/?date={selected_date}&saved=1')

    attendance_records = Attendance.objects.filter(date=selected_date)

    attendance_data = {
        str(record.student_id): record.status
        for record in attendance_records
    }

    for student in students:
        total_days = Attendance.objects.filter(student=student).count()
        present_days = Attendance.objects.filter(
            student=student,
            status='Present'
        ).count()

        if total_days > 0:
            student.attendance_percentage = round(
                (present_days / total_days) * 100, 2
            )
        else:
            student.attendance_percentage = 0

    return render(request, 'students/attendance.html', {
        'students': students,
        'selected_date': selected_date,
        'attendance_data': attendance_data,
        'saved': request.GET.get('saved'),
    })
