from django.db import models
from shows.models import Show

class Question(models.Model):
    show       = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='questions')
    text       = models.TextField()
    option_a   = models.CharField(max_length=200)
    option_b   = models.CharField(max_length=200)
    option_c   = models.CharField(max_length=200, blank=True)
    option_d   = models.CharField(max_length=200, blank=True)
    correct    = models.CharField(max_length=1, choices=[('A','A'),('B','B'),('C','C'),('D','D')])
    created_at = models.DateTimeField(auto_now_add=True)
    is_active  = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.show.name}] {self.text[:60]}"

    def correct_text(self):
        return getattr(self, f'option_{self.correct.lower()}')


class CallerLog(models.Model):
    VIA_CHOICES = [('call', 'Called in'), ('text', 'Texted in')]
    question   = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='callers')
    name       = models.CharField(max_length=100)
    via        = models.CharField(max_length=10, choices=VIA_CHOICES, default='call')
    logged_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['logged_at']

    def __str__(self):
        return f"{self.name} ({self.via}) — {self.question}"
