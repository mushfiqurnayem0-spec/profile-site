from django.shortcuts import get_object_or_404, render, redirect
from datetime import date
from .form import ProjectForm, ProjectModelForm
from .models import Project
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.views.generic import ListView,DetailView,CreateView, UpdateView,DeleteView
from django.contrib.auth.mixins import UserPassesTestMixin
from .form import ContactMessageForm



def home(request):
    my_skills = ['Python', 'Django', 'JavaScript', 'HTML', 'CSS', 'Git', 'SQL', 'Frappe', 'ERPNext', 'Power BI'
    ]
    contact = {
        'name': 'Mushfiqur Rahman',
        'profession': 'Python & Django Developer',
        
        'city': 'Dhaka, Bangladesh',\
        'email': 'mushfiqur@example.com',
        'age': 30,
        'skills': my_skills,
        'skills_count': len(my_skills),
        'is_available': True,
        
    'today': date.today()
       }
    return render(request, 'pages/home.html', contact)
# Create your views here.
def about(request):
    return render(request, 'pages/about.html')
def skills(request):
    return render(request, 'pages/skills.html')
def contact(request):
    return render(request, 'pages/contact.html')
@user_passes_test(lambda user: user.is_staff)
def add_project(request):
    if request.method == 'POST':
        form = ProjectModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pages:project_list')

          


    else:
        form = ProjectModelForm()
    return render(request, 'pages/add_project.html', {'form': form})
def edit_project(request, id):
    project = get_object_or_404(Project, id=id)

    if request.method == 'POST':
        form = ProjectModelForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('pages:project_list')
    else:
            form = ProjectModelForm(instance=project)
    return render(request, 'pages/edit_project.html', {'form': form, 'project': project})


class ProjectListView(ListView):
    model = Project
    template_name = 'pages/project_list.html'
    context_object_name = 'projects'
    ordering = '-year'
    paginate_by = 5

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'pages/project_detail.html'
    context_object_name = 'project'



class ProjectCreateView(UserPassesTestMixin, CreateView):
    model = Project
    form_class = ProjectModelForm
    template_name = 'pages/add_project.html'
    success_url = '/project_list.html'  

    def test_func(self):
        return self.request.user.is_staff




class ProjectUpdateView(UserPassesTestMixin, UpdateView):
    model = Project
    form_class = ProjectModelForm
    template_name = 'pages/edit_project.html'
    success_url = '/project_list/'
    def test_func(self):
        return self.user.is_staff



class ProjectDeleteView(UserPassesTestMixin, DeleteView):
    model = Project
    template_name = 'pages/project_confirm_delete.html'
    success_url = '/project_list'
    def test_func(self):
        return self.user.is_staff

def contact(request):

    success = False

    if request.method == 'POST':

        form = ContactMessageForm(request.POST)

        if form.is_valid():
            form.save()
            form = ContactMessageForm()
            success = True

    else:
        form = ContactMessageForm()

    return render(
        request,
        'pages/contact.html',
        {
            'form': form,
            'success': success
        }
    )

# Contact page development in feature-contact branch
# About page development in feature-about branch