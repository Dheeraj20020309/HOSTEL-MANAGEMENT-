from django.urls import path
from .import views
urlpatterns = [
    path('',views.home,name='home'),
    path('studentinfo',views.studentinfo,name='studentinfo'),
    path('profile',views.profile,name='profile'),
    path('student/<int:student_id>/attendance/', views.attendance, name='attendance'),
    path('avialable_rooms',views.available_rooms,name='available_rooms'),
    path('mess_bills',views.mess_bills, name='mess_bills'),
    path('student_mess_bills/<int:student_id>/', views.student_mess_bills, name='student_mess_bills'),
    path('student/<int:student_id>/edit/', views.editprofile, name='profile'),
    path('structures/', views.fee_structures, name='fee_structures'),
    path('payments/', views.fee_payments, name='fee_payments'),
    path('student_fees/<int:student_id>/', views.student_fee_details, name='student_fee_details'),
    path('student_fees/', views.student_fee_list, name='student_fee_list'),
    path('fees/', views.fees_home, name='fees'),
    path("attendance/", views.attendance_all, name="attendance_all"),
    path("student/<int:student_id>/attendance/", views.attendance, name="attendance"),
    path("students/", views.student_report, name="student_report"),
    path("financial/", views.financial_report, name="financial_report"),
    path("reports/", views.reports_home, name="reports_home"),


    
]