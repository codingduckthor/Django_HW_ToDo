from django.contrib import admin
from django.urls import path, include
from myapp.views import TodoView

urlpatterns = [
    path('', TodoView.as_view(), name='home'),
    path('admin/', admin.site.urls),
    path('todo/', include('myapp.urls')),
]

