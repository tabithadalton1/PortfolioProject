from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    one_sentence_summary = models.CharField(max_length=255)
    business_problem = models.TextField()
    tools_used = models.CharField(max_length=255)
    key_features = models.TextField()
    my_role = models.TextField()
    biggest_challenge = models.TextField()
    what_i_learned = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    github_link = models.URLField(blank=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('project_detail', kwargs={'slug': self.slug})

    @property
    def static_image_path(self):
        image_paths = {
            'chatbot-project': 'portfolio/images/chatbot.jpg',
            'google-ai-studio-media-project': 'portfolio/images/google-ai-studio.jpg',
            'campus-skillswap-django-project': 'portfolio/images/skillswap.jpg',
            'learning-log-django-project': 'portfolio/images/learning-log.jpg',
            'n8n-agent-workflow-project': 'portfolio/images/n8n.jpg',
        }
        return image_paths.get(self.slug, '')

    @property
    def gallery_images(self):
        galleries = {
            'n8n-agent-workflow-project': [
                {'title': 'Comms Agent', 'path': 'portfolio/images/n8n-comms.jpg'},
                {'title': 'Intake Agent', 'path': 'portfolio/images/n8n-intake.jpg'},
                {'title': 'Orchestrator Agent', 'path': 'portfolio/images/n8n-orchestrator.jpg'},
                {'title': 'Pricing Agent', 'path': 'portfolio/images/n8n-pricing.jpg'},
                {'title': 'Scheduling Agent', 'path': 'portfolio/images/n8n-scheduling.jpg'},
            ],
        }
        return galleries.get(self.slug, [])

    @property
    def static_video_path(self):
        video_paths = {
            'google-ai-studio-media-project': 'portfolio/videos/google-ai-studio-media-project.mp4',
        }
        return video_paths.get(self.slug, '')
