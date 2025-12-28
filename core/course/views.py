from django.shortcuts import render

def course_home(request):
    context = {
        'title': 'Available Courses',
        'courses': [
            {'name': 'Python Django', 'duration': '3 Months'},
            {'name': 'Data Science', 'duration': '6 Months'},
            {'name': 'Web Development', 'duration': '4 Months'},
        ]
    }
    return render(request, 'course/course_home.html', context)
