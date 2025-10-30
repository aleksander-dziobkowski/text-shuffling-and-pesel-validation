from django import forms

class PESELForm(forms.Form):
    pesel = forms.CharField(
        label="Wprowadź numer PESEL",
        max_length=11,
        min_length=11,
        widget=forms.TextInput(attrs={'placeholder': 'np. 44051401359'})
    )
