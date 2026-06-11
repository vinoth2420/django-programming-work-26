from django import forms
from TV.models import * 

class TopicForm(forms.ModelForm):
    class Meta:
        model=Topic
        fields='__all__'
        