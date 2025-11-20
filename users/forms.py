from django import forms
from .models import *

class InboxForm(forms.ModelForm):
    class Meta:
        model = Inbox
        fields = ['name', 'text', 'email', ]


    def __init__(self, *args, **kwargs):
        super(InboxForm, self).__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})