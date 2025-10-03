
from django.urls import path
from projects.views import ProjectsCreateView, ProjectsListView , ProjectsUpdateView ,TaskCreateView, TaskUpdateView, delete_task, edit_task_field ,toggle_task_complete
from projects import views

urlpatterns = [

    path('create/', ProjectsCreateView.as_view(), name='create_project'),
    path('list/', ProjectsListView.as_view(), name='list_projects'),
    path('<int:pk>/', ProjectsListView.as_view(), name='project_detail_tasks'),
    path('delete/<int:pk>/', views.ProjectDeleteView, name='delete_project'),
    path('update/<int:pk>/', ProjectsUpdateView.as_view(), name='update_project'),
    path('<int:project_id>/tasks/create/', TaskCreateView.as_view(), name='task_projects'),
    path("<int:project_id>/tasks/add-inline/", views.add_task_inline, name="add_task_inline"),
    path("tasks/<int:pk>/delete/", delete_task, name="delete_task"),
    path("tasks/<int:pk>/edit/", TaskUpdateView.as_view(), name="update_task"),
    path('tasks/<int:pk>/toggle-complete/', toggle_task_complete, name='toggle_task_complete'),
    path("tasks/<int:pk>/edit/<str:field>/", views.edit_task_field, name="edit_task_field"),
    path("tasks/<int:pk>/toggle/", views.toggle_task_complete, name="toggle_task"),
    path("projects/<int:project_id>/tasks/add-inline/", views.add_task_inline, name="add_task_inline"),
    path("projects/<int:pk>/stats/status/", views.project_task_stats, name="project_task_stats"),

    # สรุป Priority Low/Medium/High
    path("projects/<int:pk>/stats/priority/", views.project_task_priority, name="project_task_priority"),







]