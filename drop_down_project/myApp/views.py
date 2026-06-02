from django.shortcuts import render
from django.db.models import Q
from myApp.models import *

def home_page(request):

    return render(request, 'home.html')

def std_page(request):

    s_data = StudentModel.objects.all
    dept_data = DeartmentModel.objects.all

    filter_option = request.GET.get('filter_data')
    search_data = request.GET.get('search')

    if filter_option:
        filter_option = int(filter_option)
        s_data = StudentModel.objects.filter(department = filter_option)

    elif search_data:
        s_data = StudentModel.objects.filter(
            Q(name__icontains = search_data) |
            Q(department__name__icontains = search_data)
        )

    context = {
        's_data': s_data,
        'dept_data': dept_data,
        'filter_option': filter_option,
        'search_data': search_data
    }

    return render(request, 'student.html', context)