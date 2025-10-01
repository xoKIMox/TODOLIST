
from django.urls import path
from projects.views import ProjectsCreateView, ProjectsListView , ProjectsUpdateView
from projects import views

urlpatterns = [

    path('create/', ProjectsCreateView.as_view(), name='create_project'),
    path('list/', ProjectsListView.as_view(), name='list_projects'),
    path('<int:pk>/', ProjectsListView.as_view(), name='project_detail_tasks'),
    path('delete/<int:pk>/', views.ProjectDeleteView, name='delete_project'),
    path('update/<int:pk>/', ProjectsUpdateView.as_view(), name='update_project'),
]