## Project
2 Django applications

1. **Text shuffling app** 
2. **PESEL validator app** 

---

## Option 1: Running with Docker
1. **Build and start the container:**
```bash
docker-compose up --build
```
2. **Open in a browser**  
Text shuffling app - http://127.0.0.1:8000/exercise1/  
PESEL validator app - http://127.0.0.1:8000/exercise2/  

## Option 2: Running locally (without Docker)
1. **Create and activate a virtual environment:**
```python
python -m venv venv
```
**Windows**
```python
venv\Scripts\activate
```
**Linux / Mac** 
```python
source venv/bin/activate
```
2. **Install required packages:**
```python
pip install -r requirements.txt
```
3. **Run Django server:**
```python
python manage.py runserver
```
4. **Open in a browser**  
Text shuffling app - http://127.0.0.1:8000/exercise1/  
PESEL validator app - http://127.0.0.1:8000/exercise2/  

## License
[MIT](https://choosealicense.com/licenses/mit/)