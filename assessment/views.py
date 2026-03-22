import random
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Avg
from django.contrib.auth.decorators import login_required
from .models import (
    TechnicalQuestion,
    AptitudeQuestion,
    MockInterviewQuestion,
    TestSession,
    StudentAnswer
)


@login_required
def dashboard(request):
    """Dashboard landing page.

    Provides quick access to the three assessment modules:
    - Technical Assessment
    - Aptitude Test
    - Mock Interview
    """
    return render(request, 'assessment/dashboard.html')


from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404


@login_required
def profile(request):
    """Simple profile placeholder page.

    This can later be extended to include resume parsing, LinkedIn/GitHub links, etc.
    """
    return render(request, 'assessment/profile.html')


def register(request):
    """Simple user registration using Django's built-in UserCreationForm."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form,
    })


@login_required
def technical_home(request):
    subjects = ['Python', 'Java', 'DBMS', 'OS', 'CN', 'OOPs']
    difficulties = ['Easy', 'Medium', 'Hard']
    return render(request, 'assessment/technical_home.html', {
        'subjects': subjects,
        'difficulties': difficulties
    })


@login_required
def technical_test(request):
    subject = request.GET.get('subject')
    difficulty = request.GET.get('difficulty')

    questions = TechnicalQuestion.objects.all()

    if subject:
        questions = questions.filter(subject=subject)
    if difficulty:
        questions = questions.filter(difficulty=difficulty)

    questions = list(questions)
    random.shuffle(questions)
    questions = questions[:50]

    return render(request, 'assessment/technical_test.html', {
        'questions': questions,
        'subject': subject,
        'difficulty': difficulty,
        'timer_seconds': 3600  # 1 hour for 50 questions
    })


@login_required
def submit_technical(request):
    if request.method == 'POST':
        question_ids = request.POST.getlist('question_ids')
        subject = request.POST.get('subject', 'Technical')

        session = TestSession.objects.create(
            user=request.user,
            test_type='technical',
            category=subject,
            total_questions=len(question_ids)
        )

        score = 0

        for qid in question_ids:
            q = TechnicalQuestion.objects.get(id=qid)
            selected = request.POST.get(f'question_{qid}')
            is_correct = selected == q.correct_answer

            if is_correct:
                score += 1

            StudentAnswer.objects.create(
                session=session,
                question_text=q.question_text,
                student_answer=selected,
                correct_answer=q.correct_answer,
                feedback='Correct answer' if is_correct else 'Review this concept',
                score=1 if is_correct else 0,
                is_correct=is_correct
            )

        session.score = score
        session.completed_at = timezone.now()
        session.save()

        return redirect('result_page', session_id=session.id)

    return redirect('technical_home')


@login_required
def aptitude_home(request):
    sections = ['Quantitative', 'Logical', 'Verbal']
    difficulties = ['Easy', 'Medium', 'Hard']
    return render(request, 'assessment/aptitude_home.html', {
        'sections': sections,
        'difficulties': difficulties
    })


@login_required
def aptitude_test(request):
    section = request.GET.get('section')
    difficulty = request.GET.get('difficulty')

    questions = AptitudeQuestion.objects.all()

    if section:
        questions = questions.filter(section=section)
    if difficulty:
        questions = questions.filter(difficulty=difficulty)

    questions = list(questions)
    random.shuffle(questions)
    questions = questions[:50]

    return render(request, 'assessment/aptitude_test.html', {
        'questions': questions,
        'section': section,
        'difficulty': difficulty,
        'timer_seconds': 3600  # 1 hour for 50 questions
    })


@login_required
def submit_aptitude(request):
    if request.method == 'POST':
        question_ids = request.POST.getlist('question_ids')
        section = request.POST.get('section', 'Aptitude')

        session = TestSession.objects.create(
            user=request.user,
            test_type='aptitude',
            category=section,
            total_questions=len(question_ids)
        )

        score = 0

        for qid in question_ids:
            q = AptitudeQuestion.objects.get(id=qid)
            selected = request.POST.get(f'question_{qid}')
            is_correct = selected == q.correct_answer

            if is_correct:
                score += 1

            StudentAnswer.objects.create(
                session=session,
                question_text=q.question_text,
                student_answer=selected,
                correct_answer=q.correct_answer,
                feedback='Correct answer' if is_correct else (q.explanation or 'Review this topic'),
                score=1 if is_correct else 0,
                is_correct=is_correct
            )

        session.score = score
        session.completed_at = timezone.now()
        session.save()

        return redirect('result_page', session_id=session.id)

    return redirect('aptitude_home')


@login_required
def mock_home(request):
    roles = ['Software Developer', 'Python Developer', 'Data Analyst']
    interview_types = ['HR', 'Technical', 'Behavioral']
    # template file is assessment/mock.html in this project
    return render(request, 'assessment/mock.html', {
        'roles': roles,
        'interview_types': interview_types
    })


@login_required
def mock_session(request):
    role = request.GET.get('role', 'Software Developer')
    interview_type = request.GET.get('type')

    questions = MockInterviewQuestion.objects.filter(role=role)

    if interview_type:
        questions = questions.filter(question_type=interview_type)

    questions = list(questions)[:50]

    sessions = TestSession.objects.filter(user=request.user)
    technical = sessions.filter(test_type='technical')
    aptitude = sessions.filter(test_type='aptitude')
    mock = sessions.filter(test_type='mock')

    technical_avg = technical.aggregate(avg=Avg('score'))['avg'] or 0
    aptitude_avg = aptitude.aggregate(avg=Avg('score'))['avg'] or 0
    mock_avg = mock.aggregate(avg=Avg('score'))['avg'] or 0

    return render(request, 'assessment/mock_session.html', {
        'questions': questions,
        'role': role,
        'interview_type': interview_type,
        'timer_seconds': 3600,
        'technical_count': technical.count(),
        'technical_avg': round(technical_avg, 2),
        'aptitude_count': aptitude.count(),
        'aptitude_avg': round(aptitude_avg, 2),
        'mock_count': mock.count(),
        'mock_avg': round(mock_avg, 2),
        'recent_sessions': sessions.order_by('-started_at')[:8],
    })


@login_required
def submit_mock(request):
    if request.method == 'POST':
        question_ids = request.POST.getlist('question_ids')
        role = request.POST.get('role', 'Software Developer')

        session = TestSession.objects.create(
            user=request.user,
            test_type='mock',
            category=role,
            total_questions=len(question_ids)
        )

        total_score = 0

        for qid in question_ids:
            q = MockInterviewQuestion.objects.get(id=qid)
            answer = request.POST.get(f'question_{qid}', '').strip()

            score = 0
            feedback = "Answer is too short. Add more clarity and structure."
            keyword_hits = 0

            if q.keywords:
                keywords = [k.strip().lower() for k in q.keywords.split(',')]
                answer_lower = answer.lower()
                keyword_hits = sum(1 for word in keywords if word in answer_lower)

            if len(answer) > 20:
                score = 4
                feedback = "Good attempt. Try to structure it better."
            if len(answer) > 60:
                score = 6
                feedback = "Well explained answer."
            if len(answer) > 120:
                score = 8
                feedback = "Strong answer with good clarity."

            score += min(keyword_hits, 2)
            if score > 10:
                score = 10

            total_score += score

            StudentAnswer.objects.create(
                session=session,
                question_text=q.question_text,
                student_answer=answer,
                correct_answer=q.ideal_answer,
                feedback=feedback,
                score=score,
                is_correct=False
            )

        session.score = total_score
        session.completed_at = timezone.now()
        session.save()

        return redirect('result_page', session_id=session.id)

    return redirect('mock_home')


@login_required
def result_page(request, session_id):
    session = get_object_or_404(TestSession, id=session_id, user=request.user)
    answers = StudentAnswer.objects.filter(session=session)

    return render(request, 'assessment/result.html', {
        'session': session,
        'answers': answers
    })


@login_required
def progress_page(request):
    sessions = TestSession.objects.filter(user=request.user)

    technical = sessions.filter(test_type='technical')
    aptitude = sessions.filter(test_type='aptitude')
    mock = sessions.filter(test_type='mock')

    technical_avg = technical.aggregate(avg=Avg('score'))['avg'] or 0
    aptitude_avg = aptitude.aggregate(avg=Avg('score'))['avg'] or 0
    mock_avg = mock.aggregate(avg=Avg('score'))['avg'] or 0

    overall = (technical_avg + aptitude_avg + mock_avg) / 3

    if overall >= 8:
        readiness = 'Placement Ready'
    elif overall >= 5:
        readiness = 'Improving'
    else:
        readiness = 'Beginner'

    context = {
        'technical_count': technical.count(),
        'technical_avg': round(technical_avg, 2),
        'aptitude_count': aptitude.count(),
        'aptitude_avg': round(aptitude_avg, 2),
        'mock_count': mock.count(),
        'mock_avg': round(mock_avg, 2),
        'recent_sessions': sessions.order_by('-started_at')[:8],
        'readiness': readiness
    }
    return render(request, 'assessment/progress.html', context)