from django.urls import path
from .import views


urlpatterns = [
   
    path('', views.teachers_list, name='all-teachers'),
    path('add-teachers/', views.add_teachers, name="add_teachers"),
    path('update-teachers/<str:id>', views.update_teachers, name="update_teachers"),
    path('delete/<str:id>', views.delete_teachers, name="delete_teachers")

]