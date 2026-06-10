from django.db import models

class Show(models.Model):
    FREQUENCY_CHOICES = [
        ('91.7', '91.7 FM - Mombasa, Kwale, Malindi'),
        ('91.9', '91.9 FM - Lamu'),
        ('91.5', '91.5 FM - Taita Taveta'),
        ('all',  'All Frequencies'),
    ]

    name        = models.CharField(max_length=100)
    host        = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    schedule    = models.CharField(max_length=200, blank=True, help_text='e.g. Mon–Fri · 3PM–7PM')
    frequency   = models.CharField(max_length=10, choices=FREQUENCY_CHOICES, default='all')
    banner      = models.ImageField(upload_to='shows/banners/', blank=True, null=True)
    is_active   = models.BooleanField(default=True)
    order       = models.PositiveIntegerField(default=0, help_text='Slideshow order')

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name
