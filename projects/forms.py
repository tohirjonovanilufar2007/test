from django import forms
from .models import *

class ProjecForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'image', 'source_link', 'tags']
        # fields = "__all__"
        widgets = {
            'tags': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super(ProjecForm, self).__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})