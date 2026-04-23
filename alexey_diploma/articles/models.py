from django.db import models
from django.urls import reverse
from ckeditor_5.fields import CKEditor5Field


class Article(models.Model):
    title = models.CharField('Название', max_length=200)
    content = CKEditor5Field('Содержание', config_name='default')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('article_detail', args=[str(self.id)])