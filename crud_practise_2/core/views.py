from django.shortcuts import render
from core.models import Student
from core.forms import RegistrationForm
# Create your views here.
def Home(req) :
    data = Student.objects.all()
    return render(req , 'core/home.html' , {'students' : data})
def create_student(req) :
    if req.method == 'POST' :
        form = RegistrationForm(req.POST)
        if form.is_valid() :
            form.save()
            return render(req , 'core/success.html')
    else :
        form = RegistrationForm()
    return render(req , 'core/form.html' , {'form' : form})
def update_student(req , id):
    student = Student.objects.get(id = id)
    if req.method == 'POST' :
        form = RegistrationForm(req.POST , instance=student)
        if form.is_valid() :
            form.save()
            return render(req , 'core/update.html')
    else : 
        form = RegistrationForm(instance=student)
    return render(req , 'core/updateForm.html' , {'form' : form})
def delete_student(req , id) :
    student = Student.objects.filter(id = id)
    student.delete()
    return render(req , 'core/delete.html')

