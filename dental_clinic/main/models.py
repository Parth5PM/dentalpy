from django.db import models


class Appointment(models.Model):

    name=models.CharField(max_length=100)

    phone=models.CharField(max_length=15)

    email=models.EmailField()

    date=models.DateField()

    message=models.TextField(blank=True)


    def __str__(self):

        return self.name