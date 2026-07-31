from django import forms

from .models import Submission


class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ['content', 'uploaded_file']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 8, 'placeholder': 'Write your answer here...'}),
        }
