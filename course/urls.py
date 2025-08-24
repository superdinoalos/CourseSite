from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *


router = DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'reviews', ReviewViewSet, basename='reviews')
router.register(r'lessons', LessonViewSet, basename ='lessons')
router.register(r'assignments', AssignmentViewSet, basename='assignments')
router.register(r'exams', ExamViewSet, basename='exams')
router.register(r'certificates', CertificateViewSet, basename='certificates')

urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryListAPIView.as_view(), name='category-list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    path('courses/', CourseListView.as_view(), name='course-list'),
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course-detail'),
    path('courses/<int:pk>/comments/', CommentCreateView.as_view(), name='comment-create'),
]
