from django.shortcuts import render, get_object_or_404
from .models import Show

def show_list(request):
    shows = Show.objects.filter(is_active=True)
    return render(request, 'shows/show_list.html', {'shows': shows})

def show_detail(request, pk):
    show = get_object_or_404(Show, pk=pk, is_active=True)
    return render(request, 'shows/show_detail.html', {'show': show})
