from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('export/excel/', views.export_excel, name='export_excel'),
    path("zabma-report/", views.zabma_report, name="zabma_report"),
]
