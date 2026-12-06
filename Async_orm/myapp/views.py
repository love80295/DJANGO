from django.shortcuts import render
from myapp.models import Student
# Create your views here.


# synchronously
# def home(req) :
#     Students = Student.objects.all()
#     for stu in Students :
#         print(f"{stu.name} , {stu.age} , {stu.email}")
#     return render(req , 'myapp/home.html')

# asynchronoously
# async def home(req) :
#     Students = Student.objects.all()
#     async for stu in Students :
#         print(f"{stu.name} , {stu.age} , {stu.email}")
#     return render(req , 'myapp/home.html')

async def home(req) :
    # Students = Student.objects.all()
    # async for stu in Students :
    #     print(f"{stu.name} , {stu.age} , {stu.email}")
    await Student.objects.acreate(
        name = 'kunal',
        age = 26,
        email = 'kunal@gmail.com'
    )
    return render(req , 'myapp/home.html')

