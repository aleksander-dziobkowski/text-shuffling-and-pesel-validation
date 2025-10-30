import magic
from django import forms

class UploadFileForm(forms.Form):
    file = forms.FileField(label='Wybierz plik tekstowy (.txt)')
    
    def clean_file(self):
        file = self.cleaned_data['file']

    
        mime = magic.from_buffer(file.read(2048), mime=True)
        file.seek(0) 
    
        if mime not in ['text/plain']:
            raise forms.ValidationError(None)

        return file