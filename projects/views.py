from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from projects.forms import ProjectsForm
from projects.models import Projects , Tasks
from django.views.generic import CreateView , ListView , UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.shortcuts import get_object_or_404
from django.http import HttpResponse

class ProjectsCreateView(LoginRequiredMixin, CreateView):
    model = Projects
    form_class = ProjectsForm 
    template_name = 'create_projects.html'
    success_url = '/projects/list/'

    def form_valid(self, form):
        form.instance.project_owner = self.request.user
        return super().form_valid(form)
    
class ProjectsListView(LoginRequiredMixin, ListView):
    model = Projects
    template_name = 'list_projects.html'
    context_object_name = 'projects' 


    def get_queryset(self):
        return Projects.objects.filter(project_owner=self.request.user).order_by('-created_at')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        project_pk = self.kwargs.get('pk')
        
        if project_pk:
            try:
                selected_project = Projects.objects.get(pk=project_pk, project_owner=self.request.user)
                context['selected_project'] = selected_project
                context['tasks'] = Tasks.objects.filter(project=selected_project)
            except Projects.DoesNotExist:
                pass
            
        return context
    
@login_required
@require_http_methods(["DELETE"])
def ProjectDeleteView(request, pk):
    project = get_object_or_404(Projects, pk=pk, project_owner=request.user)
    project.delete()
    response = HttpResponse(status=200)
    response['HX-Redirect'] = reverse('list_projects') 
    
    return response



class ProjectsUpdateView(LoginRequiredMixin, UpdateView):
    model = Projects
    form_class = ProjectsForm
    template_name = 'update_projects.html'
    success_url = '/projects/list/'

    def form_valid(self, form):
        form.instance.project_owner = self.request.user
        return super().form_valid(form)
    
    
