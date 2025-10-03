from django import forms
from projects.models import Projects
from .models import Tasks

class ProjectsForm(forms.ModelForm):
    project_start_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    project_end_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = Projects
        fields = ['project_name', 'project_description', 'project_start_date', 'project_end_date']

    def __init__(self, *args, **kwargs):
        print("========== ProjectsForm IS RUNNING! ==========")  
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'block w-full px-3 py-2 mt-1 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500'
            })

class TaskForm(forms.ModelForm):
    task_due_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = Tasks
        fields = ["task_title", "task_description", "priority_level", "task_due_date"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for _, field in self.fields.items():
            field.widget.attrs.update({
                "class": "border rounded px-2 py-1 w-full"
            })
        # เอา label ออกถ้าไม่อยากให้โชว์ "Priority:"
        self.fields['priority_level'].label = ""
