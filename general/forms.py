from django import forms

from general.models import Utilisateur


class Subscribe(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'autocomplete': 'off',
            'class': 'form-control',
            'placeholder': ('seuemail@email.com'),
            'required': 'required'
        }),error_messages={'invalid': 'veuillez respecter le format email :seuemail@email.com ',
                        'required': "Ce champ est obligatoire"})

    def clean_email(self):
        data = self.cleaned_data.get('email')
        for instance in Utilisateur.objects.all():
            if instance.email!= data:
                raise forms.ValidationError('Email non trouvé')
        return data