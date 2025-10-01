from django import forms
from projects.models import Projects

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
