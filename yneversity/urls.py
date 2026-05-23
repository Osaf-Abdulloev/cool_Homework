from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('createcourse', views.create_course, name='create_course'),
    path('erorpage', views.erorpage, name='erorpage'),
    path('edit_course<int:pk>', views.edit_course, name='edit_course'),
    path('delete_course<int:pk>', views.delete_course, name='delete_course'),
    path('enroll_st/', views.enroll_st, name='enroll_st'),
    path('all_st/', views.all_st, name='all_st'),
    path('add_grade/<int:pk>', views.add_grade, name='add_grade'),
    path('user_grade/<int:pk>', views.grade_user, name='grade_user'),
    path('delete_grade/<int:pk>', views.delete_grade, name='delete_grade'),
    path('profile/<int:pk>', views.profile, name='profile'),
    path('join/<int:pk>', views.join, name='join'),
    path('editprof/<int:pk>', views.editprof, name='editprof')
]
