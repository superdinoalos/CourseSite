import django_filters
from .models import Course, Review

class CourseFilter(django_filters.FilterSet):
    price_min = django_filters.NumberFilter(field_name="price", lookup_expr="gte")
    price_max = django_filters.NumberFilter(field_name="price", lookup_expr="lte")
    category = django_filters.CharFilter(field_name="category", lookup_expr="iexact")
    level = django_filters.CharFilter(field_name="level", lookup_expr="iexact")
    created_by = django_filters.CharFilter(field_name="created_by__username", lookup_expr="icontains")

    class Meta:
        model = Course
        fields = ['category', 'level', 'price']


class ReviewFilter(django_filters.FilterSet):
    min_rating = django_filters.NumberFilter(field_name="rating", lookup_expr="gte")
    max_rating = django_filters.NumberFilter(field_name="rating", lookup_expr="lte")
    user = django_filters.CharFilter(field_name="user__username", lookup_expr="icontains")

    class Meta:
        model = Review
        fields = ['rating', 'user', 'course']
