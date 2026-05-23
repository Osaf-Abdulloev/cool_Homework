from django.urls import path
from . import views


urlpatterns = [
    path('reg/', views.register, name='register'),
    path('emailconfirm/', views.emailconfirm, name='emailconfirm'),
    path('login/', views.log, name='login'),
    path('logout/', views.logoutt, name='logout')
]


