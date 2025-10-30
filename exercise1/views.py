from django.views.generic import FormView
from .forms import UploadFileForm
from django.shortcuts import render
from .utils import process_text

class UploadFileView(FormView):
    template_name = 'exercise1/upload_page.html'
    form_class = UploadFileForm

    def form_valid(self, form):
        uploaded_file = form.cleaned_data['file']
        
        try:
            text = uploaded_file.read().decode('utf-8')
            
        except UnicodeDecodeError:
            error_message = "Nie udało się odczytać pliku. Upewnij się, że jest w formacie UTF-8."
            return self.render_to_response(
                self.get_context_data(form=form, error_message=error_message)
            )
            
        result = process_text(text)
        
        return self.render_to_response(
            self.get_context_data(form=form, result=result)
        )

    def form_invalid(self, form):
        error_message = "Coś poszło nie tak, wprowadź plik tekstowy"

        return self.render_to_response(
            self.get_context_data(form=form, error_message=error_message)
        )