
from django import forms
from .models import Project, ContactMessage


class ProjectForm(forms.Form):

    name = forms.CharField(
        min_length=3,
        max_length=100,
        label='Project Name'
    )

    technology = forms.CharField(
        max_length=100,
        label='Technology'
    )

    description = forms.CharField(
        widget=forms.Textarea,
        label='Description'
    )

    year = forms.IntegerField(
        label='Year'
    )

    def clean_name(self):
        name = self.cleaned_data['name']

        if Project.objects.filter(name=name).exists():
            raise forms.ValidationError(
                "This project name already exists."
            )

        return name


class ProjectModelForm(forms.ModelForm):

    name = forms.CharField(
        min_length=3,
        max_length=100
    )

    def clean_name(self):
        name = self.cleaned_data['name']

        if 'test' in name.lower():
            raise forms.ValidationError(
                "Project name cannot contain the word test."
            )

        return name
    def clean(self):
        cleaned_data = super().clean()
        year = cleaned_data.get('year')
        if year is not None and year > 2026:
            raise forms.ValidationError(
                "Year cannot be greater than 2026."



            )
        if year is not None and year < 2021:
            raise forms.ValidationError(
                "Year cannot be less than 2021."
            )
        return cleaned_data
         

    class Meta:
        model = Project
        fields = ['name', 'technology', 'description', 'year']
class ContactMessageForm(forms.ModelForm):
    message = forms.CharField(
    min_length=20,
    widget=forms.Textarea
)
    subject = forms.CharField(
    min_length=3,
    max_length=200
)

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
