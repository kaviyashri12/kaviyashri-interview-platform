from django.contrib import admin
from django.urls import path, include

from assessment import views as assessment_views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Built-in auth views (login/logout/password reset)
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/register/', assessment_views.register, name='register'),

    # Root path should serve the assessment dashboard directly
    path('', include('assessment.urls')),
    path('assessment/', include('assessment.urls')),
]