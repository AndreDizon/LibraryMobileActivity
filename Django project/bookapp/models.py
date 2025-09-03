from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class BookRecord(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    genre = models.CharField(max_length=50)
    date_added = models.DateTimeField(default=timezone.now)

    def clean(self):
        # Model-level validation for required fields
        if not self.title:
            raise ValidationError("Title is a required field.")
        if not self.author:
            raise ValidationError("Author is a required field.")
        if not self.isbn:
            raise ValidationError("ISBN is a required field.")
        if not self.published_date:
            raise ValidationError("Published date is a required field.")

    def __str__(self):
        return self.title
