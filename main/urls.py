from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    # Mana shu qatorni diqqat bilan o'zgartiring:
    path('login/', LoginView.as_view(template_name='registration/login.html'), name='login'),

    path('logout/', LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    path('', views.dashboard, name='dashboard'),
]