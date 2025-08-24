from modeltranslation.translator import register, TranslationOptions
from .models import *

@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ("course_name", "description")

@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ("lesson_name", "content")

@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ("title", "description")


@register(Exam)
class ExamTranslationOptions(TranslationOptions):
    fields = ("exam_name", )

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ("comment", )