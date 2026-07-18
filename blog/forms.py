from django import forms

class PublishForm(forms.Form):
    title = forms.CharField(max_length=100, min_length=2)
    content = forms.CharField(min_length=2)
    category = forms.IntegerField()
