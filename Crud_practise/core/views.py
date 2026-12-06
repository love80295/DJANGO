from django.shortcuts import render
from core.models import Student
from core.forms import StudentRegistration
# Create your views here.

def Home(req) :
    data  = Student.objects.all()
    return render(req , 'core/home.html' , {'students':data})
# def CreatedForm(req) :
#     form = StudentRegistration()
#     return render(req , 'core/form.html' , {'form' : form})

def Submit_data(req):
    if req.method == 'POST' :
        form = StudentRegistration(req.POST)
        if form.is_valid():
            form.save()
            return render(req , 'core/success.html')
    else :
        form = StudentRegistration()
    return render(req , 'core/form.html' , {'form' : form})

def update_student(req , id) :
    student = Student.objects.get(id=id)
    if req.method == 'POST' :
        print(req.POST)
        form = StudentRegistration(req.POST , instance=student)
        if form.is_valid():
            form.save()
            return render(req , 'core/update.html')
        else :
            print(form.errors)
            print(form.non_field_errors())
    else :
        form = StudentRegistration(instance=student)
    return render(req , 'core/updateForm.html' , {'form' : form})

def delete_student(req , id) :
    student =  Student.objects.get(id = id)
    student.delete()
    return render(req , 'core/delete.html')