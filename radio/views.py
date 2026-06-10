from django.shortcuts import render
from django.conf import settings
from shows.models import Show

def home(request):
    shows      = Show.objects.filter(is_active=True)
    stream_url = getattr(settings, 'STREAM_URL', '')
    return render(request, 'radio/home.html', {'shows': shows, 'stream_url': stream_url})
