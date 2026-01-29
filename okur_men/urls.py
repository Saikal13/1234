
# okur_men/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('men.urls')),  # теперь сайт открывается прямо с /
]
