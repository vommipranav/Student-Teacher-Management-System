from django.urls import path
from .import views


urlpatterns = [
   
    path('', views.students_list, name='all-students'),
    path('add-students/', views.add_students, name="add_students"),
    path('update-students/<str:id>', views.update_students, name="update_students"),
    path('delete/<str:id>', views.delete_students, name="delete_student")

]

