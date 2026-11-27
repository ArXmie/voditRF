from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.paginator import Paginator
from django.views.generic import ListView, FormView, CreateView, DetailView
from .forms import *
from .models import *

class MyRegistrationView(CreateView):
    form_class = UserCreateForm
    template_name = 'register.html'
    success_url = reverse_lazy('profile')

class VehicleView(ListView):
    model = Vehicle
    template_name = 'list.html'
    context_object_name = 'vehicle'
    paginate_by = 3

class RequestView(LoginRequiredMixin, FormView):
    form_class = RequestForm
    template_name = 'request.html'
    success_url = reverse_lazy('profile')

    def form_valid(self, form):
        obj = form.save(commit=False)
        obj.user = self.request.user
        obj.save()
        return super().form_valid(form)

@login_required
def RequestPKView(request, pk):
    req = get_object_or_404(Request, pk=pk)
    comment = req.commentary_set.all()
    if request.method == "POST":
        form = CommentaryForm(request.POST)
        if form.is_valid():
            f = form.save(commit=False)
            f.request = req
            f.user = request.user 
            f.save()
            return redirect('request-detail', pk=req.pk)
    else:
        form = CommentaryForm()
    return render(request, 'check_request.html', 
                  {'req': req, 
                   'comment': comment, 
                   'form': form,})

@login_required
def ProfileView(request):
    user = request.user
    list_req = Request.objects.filter(user=user)
    paginator = Paginator(list_req, 3)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, 'profile.html', {'user': user, 'page_obj': page_obj})
    