from django.shortcuts import render

def fee_home(request):
    context = {
        'title': 'Course Fees',
        'fees': [
            {'course': 'Python Django', 'amount': 5000},
            {'course': 'Data Science', 'amount': 8000},
            {'course': 'Web Development', 'amount': 6000},
        ]
    }
    return render(request, 'fee/fee_home.html', context)
