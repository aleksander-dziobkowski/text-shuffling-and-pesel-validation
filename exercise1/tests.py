from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

class UploadFileViewTests(TestCase):
    def test_upload_page_loads(self):
        response = self.client.get(reverse('upload_page'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Prześlij plik")

    def test_file_upload_and_processing(self):
        file_content = b"Hello world test"
        uploaded_file = SimpleUploadedFile("test.txt", file_content, content_type="text/plain")

        response = self.client.post(reverse('upload_page'), {'file': uploaded_file})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Wynik")
