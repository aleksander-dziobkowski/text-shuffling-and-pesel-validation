from django.views.generic.edit import FormView
from django.shortcuts import render
from .forms import PESELForm
from .utils import validate_pesel

class PeselFormView(FormView):
    template_name = 'exercise2/index.html'
    form_class = PESELForm

    def form_valid(self, form):
        pesel = form.cleaned_data['pesel']
        valid, birth_date, gender = validate_pesel(pesel)

        result = {
            'pesel': pesel,
            'valid': valid,
            'birth_date': birth_date,
            'gender': gender
        }

        return self.render_to_response(self.get_context_data(form=form, result=result))

    def form_invalid(self, form):
        error_message = "Coś poszło nie tak, wprowadź poprawny numer PESEL"
        return self.render_to_response(self.get_context_data(form=form, error_message=error_message))
