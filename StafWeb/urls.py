"""
URL configuration for StafWeb project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Course_details.views import*
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('',RegisterView.as_view(), name = "register"),
    path('',LoginView.as_view(), name = 'login'),
    # path('course/', CourseView.as_view(), name='course'),
    path('logout/',LogoutView.as_view(), name='logout'),
    path('read/',Course_readView.as_view(), name="read_courses"),
    # path("nav/",nav.as_view()),
    path("specific/<int:pk>",Course_specific.as_view(), name="specific"),
    path('certificate/',CertificateView.as_view(), name = 'certificate'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
