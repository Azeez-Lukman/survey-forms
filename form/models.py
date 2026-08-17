from django.db import models
from django.db.models.functions import Now
from django.utils import timezone


class SurveyResponse(models.Model):
    RATING_CHOICES = [
        (5, '⭐⭐⭐⭐⭐ - Excellent'),
        (4, '⭐⭐⭐⭐ - Good'),
        (3, '⭐⭐⭐ - Average'),
        (2, '⭐⭐ - Below Average'),
        (1, '⭐ - Poor'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.PositiveIntegerField(help_text="Enter your age in years")
    rating = models.IntegerField(choices=RATING_CHOICES, default=5)
    comments = models.TextField(blank=True, help_text="Any additional feedback?")
    created_at = models.DateTimeField(default=timezone.now, db_default=Now())

    def __str__(self):
        return f"{self.full_name} ({self.email}) - {self.created_at.strftime('%Y-%m-%d %H:%M')}"



