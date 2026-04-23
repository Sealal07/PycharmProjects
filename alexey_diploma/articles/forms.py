from django import forms
from .models import Article
from ckeditor_5.widgets import CKEditor5Widget


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content']
        widgets = {
            'content': CKEditor5Widget(config_name='default')
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].widget.attrs.update({'class': 'form-input', 'placeholder': 'Введите название статьи'})