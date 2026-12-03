from django.contrib.auth.views import LoginView, PasswordChangeView
from django.urls import path, reverse_lazy

from .views import logout_, profile, register

urlpatterns = [
    path('register/', register, name='register'),
    path('', LoginView.as_view(template_name='login.html', next_page=reverse_lazy('home')), name='login'),
    path('logout_/', logout_, name='logout_'),
    path('profile/', profile, name='profile'),
    path(
        'reset_pass/',
        PasswordChangeView.as_view(template_name='reset.html', success_url=reverse_lazy('profile')),
        name='reset_pass',
    ),
]
