from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator,MaxValueValidator
from django.conf import settings


class Category(models.Model):
    category_name = models.CharField(max_length=255)

    def __str__(self):
        return self.category_name

class SubCategory(models.Model):
    category = models.ForeignKey(Category, related_name='sub_categories', on_delete=models.CASCADE)
    subcategory_name = models.CharField(max_length=255)

    def __str__(self):
        return self.subcategory_name

class UserProfile(AbstractUser):
    ROLE_CHOICES = (
        ('client', 'Client'),
        ('teacher', 'Teacher'),
        ('administrator', 'Administrator'),
    )


    email = models.EmailField(unique=True)
    role = models.CharField(max_length=32, choices=ROLE_CHOICES, default='client')
    full_name = models.CharField(max_length=500, null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', null=True, blank=True)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.role})"


class Course(models.Model):
    LEVEL_CHOICES = (
        ('beginner', 'Начальный'),
        ('intermediate', 'Средний'),
        ('advanced', 'Продвинутый'),
    )

    CATEGORY_CHOICES = (
        ('programming', 'Программирование'),
        ('marketing', 'Маркетинг'),
        ('design', 'Дизайн'),
    )

    course_name = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    level = models.CharField(max_length=50, choices=LEVEL_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_by = models.ForeignKey('UserProfile', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name

class Lesson(models.Model):
    lesson_name = models.CharField(max_length=255)
    lesson_videos = models.ImageField(upload_to='lessons/', blank=True, null=True)
    content = models.TextField()
    course = models.ForeignKey('Course', on_delete=models.CASCADE, related_name='lessons')

    def __str__(self):
        return f"{self.lesson_name} ({self.course.course_name})"


class Assignment(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    due_date = models.DateTimeField()

    course = models.ForeignKey(
        'Course',
        on_delete=models.CASCADE,
        related_name='assignments'
    )

    students = models.ManyToManyField('course.UserProfile')


    def __str__(self):
        return f"{self.title} ({self.course.course_name})"


class Exam(models.Model):
    exam_name = models.CharField(max_length=255)
    course = models.ForeignKey('Course', on_delete=models.CASCADE, related_name='exams' )
    passing_score = models.PositiveIntegerField()
    duration = models.DurationField()

    def __str__(self):
        return f"{self.exam_name} ({self.course.course_name})"




class Certificate(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='certificates'
    )
    course = models.ForeignKey(
        'Course',
        on_delete=models.CASCADE,
        related_name='certificates'
    )
    date_issued = models.DateField(auto_now_add=True)
    certificate_url = models.URLField()

    def __str__(self):
        return f"Сертификат: {self.user.get_full_name() or self.user.username} - {self.course.title}"


class Review(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews',
        limit_choices_to={'role': 'client'}
    )
    course = models.ForeignKey(
        'Course',
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.user.username} for {self.course.course_name} — Rating: {self.rating}"

class Comment(models.Model):
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name='comments'
    )
    author = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name='comments'
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.author} on {self.course}'