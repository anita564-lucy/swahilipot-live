import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from shows.models import Show
from .models import Question, CallerLog

def host_dashboard(request):
    shows = Show.objects.filter(is_active=True)
    return render(request, 'qa/host_dashboard.html', {'shows': shows})

@require_POST
def launch_question(request):
    data       = json.loads(request.body)
    show       = get_object_or_404(Show, pk=data['show_id'])
    question   = Question.objects.create(
        show     = show,
        text     = data['text'],
        option_a = data['option_a'],
        option_b = data['option_b'],
        option_c = data.get('option_c', ''),
        option_d = data.get('option_d', ''),
        correct  = data['correct'],
    )
    return JsonResponse({'success': True, 'question_id': question.id})

@require_POST
def log_caller(request):
    data     = json.loads(request.body)
    question = get_object_or_404(Question, pk=data['question_id'])
    caller   = CallerLog.objects.create(
        question = question,
        name     = data['name'],
        via      = data['via'],
    )
    callers  = list(question.callers.values('id', 'name', 'via'))
    return JsonResponse({'success': True, 'callers': callers})

@require_POST
def delete_caller(request):
    data   = json.loads(request.body)
    caller = get_object_or_404(CallerLog, pk=data['caller_id'])
    caller.delete()
    return JsonResponse({'success': True})

def question_history(request):
    show_id   = request.GET.get('show_id')
    questions = Question.objects.select_related('show').prefetch_related('callers')
    if show_id:
        questions = questions.filter(show_id=show_id)
    return JsonResponse({'questions': [
        {
            'id': q.id, 'show': q.show.name, 'text': q.text,
            'correct': q.correct, 'correct_text': q.correct_text(),
            'callers': [{'name': c.name, 'via': c.via} for c in q.callers.all()],
            'created_at': q.created_at.strftime('%d %b %Y, %H:%M'),
        } for q in questions
    ]})
