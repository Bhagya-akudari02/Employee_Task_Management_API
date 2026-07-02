from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # <-- Change 'split' to 'urls'
    path('api/', include('tasks.urls')),
]