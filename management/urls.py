
from django.contrib import admin
from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('login/', views.user_login, name="login"),
    path('admin/', admin.site.urls),
    path('', views.landing, name='home'),
    path('students/', include('students.urls')),
    path('teachers/', include('teachers.urls')),
    #path('students/', views.student_list, name="students_page")
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
