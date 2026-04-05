from django.shortcuts import render, redirect
from .models import Person

def index(request):
    query = request.GET.get('q')

    if query:
        persons = Person.objects.filter(name__icontains=query)
    else:
        persons = Person.objects.all()

    return render(request, 'index.html', {'persons': persons})


def add_data(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        Person.objects.create(name=name, age=age)
        return redirect('index')
    return render(request, 'form.html')


def edit_data(request, id):
    data = Person.objects.get(id=id)
    if request.method == "POST":
        data.name = request.POST.get("name")
        data.age = request.POST.get("age")
        data.save()
        return redirect('index')
    return render(request, 'form.html', {'data': data})


def delete_data(request, id):
    data = Person.objects.get(id=id)
    data.delete()
    return redirect('index')