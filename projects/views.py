from django.shortcuts import render ,redirect ,get_object_or_404
from django.urls import reverse, reverse_lazy
from projects.forms import ProjectsForm, TaskForm
from projects.models import Projects , Tasks
from django.views.generic import CreateView , ListView , UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST, require_http_methods
from django.http import HttpResponse ,JsonResponse
from django.middleware.csrf import get_token
from django.template.loader import render_to_string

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
                selected_project = Projects.objects.get(
                    pk=project_pk, 
                    project_owner=self.request.user
                )
                context['selected_project'] = selected_project

                tasks = Tasks.objects.filter(project=selected_project)
                context['tasks'] = tasks
                context['task_form'] = TaskForm()

                context['completed_count'] = tasks.filter(is_completed=True).count()
                context['pending_count'] = tasks.filter(is_completed=False).count()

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
    
class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Tasks
    form_class = TaskForm
    template_name = "task_projects.html"   # ใช้ template ที่คุณมี

    def form_valid(self, form):
        project_id = self.kwargs.get("project_id")
        project = get_object_or_404(Projects, id=project_id, project_owner=self.request.user)

        form.instance.project = project
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("project_detail_tasks", kwargs={"pk": self.kwargs["project_id"]})

@login_required
def add_task_inline(request, project_id):
    project = get_object_or_404(Projects, pk=project_id, project_owner=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.owner = request.user
            task.save()
    return redirect("project_detail_tasks", pk=project.pk)


@login_required
def delete_task(request, pk):
    task = get_object_or_404(Tasks, pk=pk, owner=request.user)
    project_id = task.project.pk
    if request.method == "POST":
        task.delete()
        return redirect("project_detail_tasks", pk=project_id)
    return redirect("project_detail_tasks", pk=project_id)

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Tasks
    form_class = TaskForm
    template_name = "update_task.html"

    def get_success_url(self):
        return reverse_lazy("project_detail_tasks", kwargs={"pk": self.object.project.pk})



@login_required
def toggle_task_complete(request, pk):
    task = get_object_or_404(Tasks, pk=pk, owner=request.user)
    task.is_completed = not task.is_completed
    task.save()

    # ไม่ต้อง render partial กลับมา
    return HttpResponse(status=204)

def edit_task_field(request, pk, field):
    task = get_object_or_404(Tasks, pk=pk)

    if request.method == "POST":
        new_value = request.POST.get("value").strip()

        if not new_value:  # ถ้าเว้นว่าง
            if field == "task_title":
                new_value = "_"
            elif field == "task_description":
                new_value = "_"
            elif field == "task_due_date":
                new_value = None

        setattr(task, field, new_value)
        task.save()

        # Title
        if field == "task_title":
            return HttpResponse(f"""
                <span hx-get="/projects/tasks/{task.pk}/edit/{field}/"
                      hx-trigger="click"
                      hx-target="this"
                      hx-swap="outerHTML"
                      class="cursor-pointer font-normal">
                    {task.task_title}
                </span>
            """)
            

        # Description
        if field == "task_description":
            return HttpResponse(f"""
                <span hx-get="/projects/tasks/{task.pk}/edit/{field}/"
                      hx-trigger="click"
                      hx-target="this"
                      hx-swap="outerHTML"
                      class="cursor-pointer text-black">
                    {task.task_description}
                </span>
            """)

        # Priority
        if field == "priority_level":
            display_value = task.get_priority_level_display()
            return HttpResponse(f"""
                <span hx-get="/projects/tasks/{task.pk}/edit/{field}/"
                      hx-trigger="click"
                      hx-target="this"
                      hx-swap="outerHTML"
                      class="cursor-pointer font-normal">
                    Priority: {display_value}
                </span>
            """)

        # Due Date
        if field == "task_due_date":
            return HttpResponse(f"""
                <span hx-get="/projects/tasks/{task.pk}/edit/{field}/"
                      hx-trigger="click"
                      hx-target="this"
                      hx-swap="outerHTML"
                      class="cursor-pointer font-normal">
                    Due: {task.task_due_date or "None"}
                </span>
            """)

    csrf_token = get_token(request)

    # Inline Form
    if field == "task_title" or field == "task_description":
        return HttpResponse(f"""
    <form hx-post="/projects/tasks/{task.pk}/edit/{field}/"
          hx-trigger="keyup[enter] from:input, blur from:input"
          hx-target="this"
          hx-swap="outerHTML"
          method="POST"
          onsubmit="return false;">
        <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
        <input type="text" name="value" value="{getattr(task, field)}" 
               class="border px-2 py-1 rounded font-normal w-full"
               autofocus>
    </form>
""")

    if field == "priority_level":
        return HttpResponse(f"""
            <form hx-post="/projects/tasks/{task.pk}/edit/{field}/"
                  hx-trigger="change "
                  hx-target="this"
                  hx-swap="outerHTML"
                  method="POST">
                <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
                <select name="value" class="border px-2 py-1 rounded">
                    <option value="L" {"selected" if task.priority_level == "L" else ""}>Low</option>
                    <option value="M" {"selected" if task.priority_level == "M" else ""}>Medium</option>
                    <option value="H" {"selected" if task.priority_level == "H" else ""}>High</option>
                </select>
            </form>
        """)

    if field == "task_due_date":
        return HttpResponse(f"""
            <form hx-post="/projects/tasks/{task.pk}/edit/{field}/"
                  hx-trigger="change"
                  hx-target="this"
                  hx-swap="outerHTML"
                  method="POST">
                <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
                <input type="date" name="value" value="{task.task_due_date or ''}"
                       class="border px-2 py-1 rounded">
            </form>
        """)

@login_required
@require_POST
def add_task_inline(request, project_id):
    project = get_object_or_404(Projects, pk=project_id, project_owner=request.user)

    # สร้าง Task ใหม่แบบว่าง
    task = Tasks.objects.create(
        project=project,
        owner=request.user,
        task_title="",
        task_description="",
        task_status=Tasks.Status.TODO,
        priority_level=Tasks.Priority.MEDIUM,
        task_due_date=None,
        is_completed=False,
    )

    row_html = render_to_string("partials/task_item.html", {"task": task}, request=request)

    return HttpResponse(
        f"""
        <script>
        var emptyRow = document.getElementById("empty-row");
        if (emptyRow) emptyRow.remove();
        </script>
        {row_html}
        """
    )
    
@login_required
def project_task_stats(request, pk):
    project = get_object_or_404(Projects, pk=pk, project_owner=request.user)
    tasks = Tasks.objects.filter(project=project)

    data = {
        "completed": tasks.filter(is_completed=True).count(),
        "pending": tasks.filter(is_completed=False).count(),
        "total": tasks.count(),


    }
    return JsonResponse(data)



@login_required
def project_task_priority(request, pk):
    project = get_object_or_404(Projects, pk=pk, project_owner=request.user)
    tasks = Tasks.objects.filter(project=project)

    data = {
        "low": tasks.filter(priority_level=Tasks.Priority.LOW).count(),
        "medium": tasks.filter(priority_level=Tasks.Priority.MEDIUM).count(),
        "high": tasks.filter(priority_level=Tasks.Priority.HIGH).count(),


    }
    return JsonResponse(data)