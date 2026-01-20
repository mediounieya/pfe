from django.forms import ModelForm
from django import forms

from Magasin.models import Article, Commande

def validate_digits_letters_espace(word):
    for char in word:
        if not char.isdigit() and not char.isalpha() and char != " " and char != "'":
            return False
    return True
def validate_digits_letters(word):
    for char in word:
        if not char.isdigit():
            return False
    return True

class ArticleAdd(forms.ModelForm):
    class Meta:
        model = Article
        fields = '__all__'

        error_messages = {
            'code_article': {'required': "Ce champ est obligatoire", },
            'nom_article': {'required': "Ce champ est obligatoire", },
            'desc_article': {'required': "Ce champ est obligatoire", },
            'dispo_article': {'required': "Ce champ est obligatoire", },
            'categorie': {'required': "Ce champ est obligatoire", },
        }

    def clean_desc_article(self):
            data = self.cleaned_data.get('desc_article')
            if not data.islower():
                raise forms.ValidationError("La description de l'article devrait être en minuscule")
            if not validate_digits_letters_espace(data[0]) or "'" in data[0]:
                raise forms.ValidationError(
                    "La description de l'article doit pas commancer par des caractères spéciaux.")
                data.strip()
            return data
    def clean_desc_article(self):
            data = self.cleaned_data.get('desc_article')
            if not data.islower():
                raise forms.ValidationError("La description de l'article devrait être des lettres en minuscule")
            if not validate_digits_letters_espace(data[0]) or "'" in data[0]:
                raise forms.ValidationError(
                    "La description de l'article doit pas commancer par des caractères spéciaux.")
                data.strip()
            return data
    def clean_dispo_article(self):
            data = self.cleaned_data.get('dispo_article')
            if not data > 0:
                raise forms.ValidationError(
                        "Le Numéro disponible d'article doit etre positive.")
            return data
    def clean_categorie(self):
            data = self.cleaned_data.get('categorie')
            if not data.islower():
                raise forms.ValidationError("Catégorie de l'article devrait être des lettres  en minuscule")
            if not validate_digits_letters_espace(data[0]) or "'" in data[0]:
                raise forms.ValidationError(
                    "La description de l'article doit pas commancer par des caractères spéciaux.")
                data.strip()
            return data

    def clean_nom_article(self):
        data = self.cleaned_data.get('nom_article')
        if not data.islower():
            raise forms.ValidationError("Le nom de l'article devrait être des lettres  en minuscule")
        if not validate_digits_letters_espace(data[0]) or "'" in data[0]:
            raise forms.ValidationError(
                "La description de l'article doit pas commancer par des caractères spéciaux.")
            data.strip()
        return data

    def clean_code_article(self):
        data = self.cleaned_data.get('code_article')
        if not data.isupper():
            raise forms.ValidationError("Le code d'article devrait être des lettres  en majuscule")
        if not validate_digits_letters_espace(data[0]) or "'" in data[0]:
            raise forms.ValidationError(
                "La description de l'article doit pas commancer par des caractères spéciaux.")
            data.strip()
        return data
class CommandeAdd(forms.ModelForm):
    class Meta:
        model = Commande
        fields = '__all__'
        widgets = {
        }
        error_messages = {
            'adresse': {'required': "Ce champ est obligatoire",},
        }
