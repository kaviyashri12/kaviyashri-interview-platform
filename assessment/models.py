from django.db import models
from django.contrib.auth.models import User


class TechnicalQuestion(models.Model):
    SUBJECT_CHOICES = [
        ('Python', 'Python'),
        ('Java', 'Java'),
        ('DBMS', 'DBMS'),
        ('OS', 'Operating System'),
        ('CN', 'Computer Networks'),
        ('OOPs', 'OOPs'),
    ]

    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    question_text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_answer = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.subject} - {self.question_text[:50]}"


class AptitudeQuestion(models.Model):
    SECTION_CHOICES = [
        ('Quantitative', 'Quantitative'),
        ('Logical', 'Logical'),
        ('Verbal', 'Verbal'),
    ]

    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    section = models.CharField(max_length=50, choices=SECTION_CHOICES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    question_text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_answer = models.CharField(max_length=255)
    explanation = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.section} - {self.question_text[:50]}"


class MockInterviewQuestion(models.Model):
    ROLE_CHOICES = [
        ('Software Developer', 'Software Developer'),
        ('Python Developer', 'Python Developer'),
        ('Data Analyst', 'Data Analyst'),
    ]

    TYPE_CHOICES = [
        ('HR', 'HR'),
        ('Technical', 'Technical'),
        ('Behavioral', 'Behavioral'),
    ]

    role = models.CharField(max_length=100, choices=ROLE_CHOICES)
    question_type = models.CharField(max_length=30, choices=TYPE_CHOICES)
    question_text = models.TextField()
    ideal_answer = models.TextField()
    keywords = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.role} - {self.question_type}"


class TestSession(models.Model):
    TEST_TYPES = [
        ('technical', 'Technical'),
        ('aptitude', 'Aptitude'),
        ('mock', 'Mock'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    test_type = models.CharField(max_length=20, choices=TEST_TYPES)
    category = models.CharField(max_length=100)
    score = models.IntegerField(default=0)
    total_questions = models.IntegerField(default=0)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.test_type} - {self.category}"


class StudentAnswer(models.Model):
    session = models.ForeignKey(TestSession, on_delete=models.CASCADE)
    question_text = models.TextField()
    student_answer = models.TextField(blank=True, null=True)
    correct_answer = models.TextField(blank=True, null=True)
    feedback = models.TextField(blank=True, null=True)
    score = models.IntegerField(default=0)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.session.user.username} - {self.session.test_type}"