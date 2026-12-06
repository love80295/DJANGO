from django.contrib import admin
from django.urls import path , include
from blog import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , views.Home , name='Home'),
    path('contact/' , views.Contact , name = 'Contact'),
    path('silk/', include('silk.urls', namespace='silk'))
]
