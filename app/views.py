from django.shortcuts import render
from django.shortcuts import redirect
from .models import student
from django.db.models import Avg,Sum,Min,Max,Count
from django.contrib.auth.decorators import login_required
from app.forms import studentForm



def index(request):
    return render(request, 'app/index.html')
    

@login_required
def home(request):
    m=student.objects.all()
    m=student.objects.get(id=3)
    m=student.objects.filter(fees__gt=20000)#condition based record
    m=student.objects.filter(name__exact=3)#exact match
    m=student.objects.filter(name__contains='vish')#contains
    m=student.objects.filter(name__startswith='m')
    m=student.objects.filter(name__endswith='h')
    m=student.objects.filter(id__in=[1,3])
    m=student.objects.filter(fees__range=[20000,30000])& student.objects.filter(name__contains='vish')
    m=student.objects.filter(name__contains='vish') | student.objects.filter(name__contains='mohit')
    m=student.objects.only('name','fees')
    return render(request, 'app/home.html',{'m':m})


@login_required
def values(request):
    m=student.objects.values_list('name','fees')
    return render(request, 'app/values.html',{'m':m})


@login_required
def aggregate(request):
   m=student.objects.aggregate(Avg('fees'),Sum('fees'),Min('fees'),Max('fees'),Count('id'))
   return render(request, 'app/aggregate.html',{'m':m})


@login_required
def delete(request, id):
    m = student.objects.get(id=id)
    m.delete()
    return redirect('/')


def insert(request):
    f=studentForm()
    if request.method=='POST':
         f=studentForm(request.POST)
         if f.is_valid():
             print("valid....!")
             f.save()
    return render(request,'app/insert.html',{'f':f})


def update(request, id):
    m = student.objects.get(id=id)

    if request.method == 'POST':
        f = studentForm(request.POST, instance=m)
        if f.is_valid():
            f.save()
            return redirect('/')

    else:
        f = studentForm(instance=m)

    return render(request, 'app/update.html', {'form': f})