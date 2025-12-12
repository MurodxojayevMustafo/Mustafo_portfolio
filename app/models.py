from django.db import models

class Portfolio(models.Model):
    image = models.ImageField()
    title = models.CharField()
    link = models.CharField()

    def __str__(self):
        return self.title

class Comments(models.Model):
    image = models.ImageField()
    name = models.CharField()
    job = models.CharField()
    description = models.TextField()

    def __str__(self):
        return self.name