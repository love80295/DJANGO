from django.urls import path
from myapp.views import AllStudentView , StudentListView
urlpatterns = [
    path('' , AllStudentView.as_view() , name='all_students'),
    path('students/' , StudentListView.as_view() , name='students'),
]