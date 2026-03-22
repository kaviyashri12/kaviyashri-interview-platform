from django.urls import path
from . import views

urlpatterns = [
    # Dashboard & quick navigation
    path('', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),

    # Technical assessment module
    path('technical/', views.technical_home, name='technical_home'),
    path('technical/test/', views.technical_test, name='technical_test'),
    path('technical/submit/', views.submit_technical, name='submit_technical'),

    path('aptitude/', views.aptitude_home, name='aptitude_home'),
    path('aptitude/test/', views.aptitude_test, name='aptitude_test'),
    path('aptitude/submit/', views.submit_aptitude, name='submit_aptitude'),

    path('mock/', views.mock_home, name='mock_home'),
    path('mock/session/', views.mock_session, name='mock_session'),
    path('mock/submit/', views.submit_mock, name='submit_mock'),

    path('result/<int:session_id>/', views.result_page, name='result_page'),
    path('progress/', views.progress_page, name='progress_page'),
]