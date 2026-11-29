from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('skills/', views.skills, name='skills'),
    path('contact/', views.contact, name='contact'),
    path('add_project/', views.add_project, name='add_project'),
    path(
    'add_project_cbv/',
    views.ProjectCreateView.as_view(),
    name='add_project_cbv'
),
    path('project_list/', views.ProjectListView.as_view(), name='project_list'),
    path('project/<int:id>/edit/',views.edit_project, name='edit_project'), 
    path(
    'project/<int:pk>/update/',
    views.ProjectUpdateView.as_view(),
    name='project_update'
),
    path('project/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path(
    'project/<int:pk>/delete/',
    views.ProjectDeleteView.as_view(),
    name='project_delete'
),
path('contact/', views.contact, name='contact'),

    
]