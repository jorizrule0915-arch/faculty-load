from django.urls import path

from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('colleges/<str:code>/', views.college_detail, name='college_detail'),
    path('programs/<int:pk>/', views.program_detail, name='program_detail'),
    path('setup/', views.setup_needed, name='setup_needed'),
    path('terms/new/', views.term_create, name='term_create'),
    path('term-setup/', views.term_setup, name='term_setup'),
    path('switch/', views.switch, name='switch'),
    path('finalize/', views.finalize, name='finalize'),

    path('faculty/', views.faculty_list, name='faculty_list'),
    path('faculty/<int:pk>/', views.faculty_load, name='faculty_load'),
    path('faculty/<int:pk>/edit/', views.faculty_edit, name='faculty_edit'),

    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:pk>/', views.course_edit, name='course_edit'),

    path('sections/', views.section_list, name='section_list'),
    path('sections/<int:pk>/', views.class_program, name='class_program'),
    path('sections/<int:pk>/action/', views.section_action, name='section_action'),

    path('loading/', views.loading, name='loading'),
    path('classes/<int:pk>/action/', views.offering_action, name='offering_action'),

    path('schedule/', views.schedule, name='schedule'),
    path('schedule/auto/', views.auto_schedule, name='auto_schedule'),
    path('schedule/suggest/', views.suggest_schedule, name='suggest_schedule'),
    path('schedule/suggest/review/', views.suggest_review, name='suggest_review'),
    path('schedule/lock/', views.bulk_lock, name='bulk_lock'),
    path('schedule/check/', views.meeting_check, name='meeting_check'),
    path('schedule/save/', views.meeting_save, name='meeting_save'),
    path('schedule/meetings/<int:pk>/', views.meeting_action, name='meeting_action'),
    path('issues/', views.issues, name='issues'),
    path('requests/', views.requests_inbox, name='requests_inbox'),

    path('rooms/', views.room_list, name='room_list'),
    path('rooms/<int:pk>/', views.room_util, name='room_util'),
    path('rooms/<int:pk>/edit/', views.room_edit, name='room_edit'),

    path('upload/<str:kind>/template/', views.data_template, name='data_template'),
    path('upload/<str:kind>/', views.data_import, name='data_import'),
    path('tutorial/done/', views.tutorial_done, name='tutorial_done'),

    path('manage/', views.manage, name='manage'),
    path('manage/programs/<int:pk>/', views.program_edit, name='program_edit'),
    path('manage/accounts/<int:pk>/', views.account_edit, name='account_edit'),

    path('exports/', views.exports, name='exports'),
    path('export/<str:kind>/', views.export, name='export_all'),
    path('export/<str:kind>/<int:pk>/', views.export, name='export_one'),
]
