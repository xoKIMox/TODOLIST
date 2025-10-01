from django.db import models 
from users.models import User

class Projects(models.Model):
    project_id = models.AutoField(primary_key=True)
    project_name = models.CharField(max_length=200)
    project_description = models.TextField()
    project_start_date = models.DateField(null=True, blank=True)
    project_end_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    project_owner = models.ForeignKey('users.User', on_delete=models.CASCADE)


class Tasks(models.Model):
    class Status(models.TextChoices):
        TODO = 'TD', 'To-Do'
        IN_PROGRESS = 'IP', 'In Progress'
        DONE = 'DN', 'Done'

    class Priority(models.TextChoices):
        LOW = 'L', 'Low'
        MEDIUM = 'M', 'Medium'
        HIGH = 'H', 'High'

    task_id = models.AutoField(primary_key=True)
    task_title = models.CharField(max_length=200)
    task_description = models.TextField(blank=True)
    task_status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.TODO
    )
    priority_level = models.CharField(
        max_length=1,
        choices=Priority.choices,
        default=Priority.MEDIUM 
    )
    task_due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    project = models.ForeignKey(Projects, on_delete=models.CASCADE, related_name='tasks')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')

    def __str__(self):
        return self.task_title

