from django.contrib import admin
from django.urls import path
from flaws import views  # Import your views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Home
    path('', views.home, name='home'),
    
    # The 5 Flaws
    path('sql/', views.sql_injection, name='sql'),
    path('xss/', views.xss, name='xss'),
    path('idor/<int:user_id>/', views.idor, name='idor'), # Note the <int:user_id>
    path('csrf/', views.csrf, name='csrf'),
    path('logging/', views.logging_flaw, name='logging'),
]