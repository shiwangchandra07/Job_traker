from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import ApplicationForm, SignUpForm
from .models import Application


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = 'tracker/signup.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Account created successfully. Please log in.')
        return response


class UserLoginView(LoginView):
    template_name = 'tracker/login.html'


class UserLogoutView(LogoutView):
    next_page = 'login'


@login_required
def dashboard(request):
    applications = Application.objects.filter(user=request.user)

    query = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '')
    type_filter = request.GET.get('type', '')

    if query:
        applications = applications.filter(
            Q(company_name__icontains=query) |
            Q(role_title__icontains=query) |
            Q(location__icontains=query)
        )
    if status_filter:
        applications = applications.filter(status=status_filter)
    if type_filter:
        applications = applications.filter(application_type=type_filter)

    stats = {
        'total': Application.objects.filter(user=request.user).count(),
        'applied': Application.objects.filter(user=request.user, status='applied').count(),
        'interview': Application.objects.filter(user=request.user, status='interview').count(),
        'offer': Application.objects.filter(user=request.user, status='offer').count(),
        'rejected': Application.objects.filter(user=request.user, status='rejected').count(),
    }

    context = {
        'applications': applications,
        'stats': stats,
        'query': query,
        'status_filter': status_filter,
        'type_filter': type_filter,
        'status_choices': Application.STATUS_CHOICES,
        'type_choices': Application.APPLICATION_TYPE_CHOICES,
    }
    return render(request, 'tracker/dashboard.html', context)


@login_required
def application_detail(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    return render(request, 'tracker/application_detail.html', {'application': application})


@login_required
def application_create(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, 'Application added successfully.')
            return redirect('dashboard')
    else:
        form = ApplicationForm()
    return render(request, 'tracker/application_form.html', {'form': form, 'title': 'Add Application'})


@login_required
def application_update(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application updated successfully.')
            return redirect('dashboard')
    else:
        form = ApplicationForm(instance=application)
    return render(request, 'tracker/application_form.html', {'form': form, 'title': 'Edit Application'})


@login_required
def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    if request.method == 'POST':
        application.delete()
        messages.success(request, 'Application deleted.')
        return redirect('dashboard')
    return render(request, 'tracker/application_confirm_delete.html', {'application': application})
