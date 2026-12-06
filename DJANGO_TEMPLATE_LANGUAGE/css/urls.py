from django.urls import path
from css.views import learn
urlpatterns = [
    path('dj/' , learn),
]
