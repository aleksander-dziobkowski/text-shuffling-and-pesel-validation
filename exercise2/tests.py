from django.test import TestCase
from .views import validate_pesel

class ValidatePeselFunctionTests(TestCase):

    def test_valid_pesel_1900s_male(self):
        pesel = "44051401359"
        valid, birth_date, gender = validate_pesel(pesel)
        self.assertTrue(valid)
        self.assertEqual(birth_date, "14-05-1944")
        self.assertEqual(gender, "Mężczyzna")

    def test_valid_pesel_2000s_male(self):
        pesel = "02211301453"
        valid, birth_date, gender = validate_pesel(pesel)
        self.assertTrue(valid)
        self.assertEqual(birth_date, "13-01-2002")
        self.assertEqual(gender, "Mężczyzna")

    def test_invalid_length(self):
        pesel = "123456789"  
        valid, birth_date, gender = validate_pesel(pesel)
        self.assertFalse(valid)
        self.assertIsNone(birth_date)
        self.assertIsNone(gender)

    def test_non_digit_characters(self):
        pesel = "abcdefghijk"
        valid, birth_date, gender = validate_pesel(pesel)
        self.assertFalse(valid)

    def test_wrong_control_digit(self):
        pesel = "44051401358"  
        valid, birth_date, gender = validate_pesel(pesel)
        self.assertFalse(valid)

    def test_invalid_month(self):
        pesel = "44131401359" 
        valid, birth_date, gender = validate_pesel(pesel)
        self.assertFalse(valid)
