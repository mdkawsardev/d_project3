from django.db import models

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=250)
    email = models.EmailField(max_length=50)
    phone = models.CharField(max_length=12)
    desc = models.TextField()
    time = models.TimeField()
    def __str__(self):
        return self.name
