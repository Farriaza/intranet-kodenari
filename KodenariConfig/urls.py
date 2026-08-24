from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('servicios.urls')),
    
    # Rutas de Login y Logout integradas de Django
    path('accounts/login/', auth_views.LoginView.as_view(template_name='servicios/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='index'), name='logout'),
    
    # Rutas de tu app
    path('', include('servicios.urls')),
]