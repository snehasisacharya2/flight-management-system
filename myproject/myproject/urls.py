# myproject/urls.py
from django.contrib import admin
from django.urls import path, include  # 🚀 Make sure 'include' is imported here!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('base.urls')),          # Links your home, booking, history views
    path('auth/', include('user_auth.urls')), # 🚀 THIS LINE FIXES THE ERROR
]