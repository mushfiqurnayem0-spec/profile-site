from django.db import models


class Project(models.Model):

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    technology = models.CharField(max_length=100)
    year = models.IntegerField()

    github_url = models.URLField(
        blank=True,
        null=True
    )

    live_demo_url = models.URLField(
        blank=True,
        null=True
    )

    key_features = models.TextField(
        blank=True
    )

    image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True
    )


    category = models.ForeignKey(
        'Category',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='projects'
    )

    technologies = models.ManyToManyField(
        'Technology',
        blank=True,
        related_name='projects'
    )

    def __str__(self):
        return self.name


class Category(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name




class ProjectImage(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='gallery'
    )

    image = models.ImageField(
        upload_to='projects/gallery/'
    )

    caption = models.CharField(
        max_length=200,
        blank=True
    )

    def __str__(self):
        return self.project.name + " Image"


class Technology(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name
    