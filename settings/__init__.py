import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://web-agr.chitai-gorod.ru/web/api/"
API_BASE_URL = "https://web-agr.chitai-gorod.ru/web/api/"

# Настройки авторизации
TOKEN = "Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJodHRwczovL3VzZXItcmlnaHQiLCJzdWIiOjIzMzkwNzg0LCJpYXQiOjE3NzQ5NjcwNTAsImV4cCI6MTc3NDk3MDY1MCwidHlwZSI6MjAsImp0aSI6IjAxOWQ0NDQ3LWQyOWMtNzVkNC1hNGVlLWVkMmI0Y2M0MWRmNyIsInJvbGVzIjoxMH0.iqFamXxGsOj_BO-YwbUx-1PgGlKhldpnlyJ8jesAPa7VI198b4cbCbCLNgqASYWe4PDmvvESq2SZg-PsPs2PC5p7hUqb50bjhH7PIN3vBSqKSdbqb6QZv0tvXjtiRal8ObndypQB22ZB-m3Ms87EVQjYhdyj5Nf-qDrsuelc3eqQK7qaMQR93TwnNBVOVKQxNUFhDtWWmd3WaK1MTjgeu2y_rq-FUMBNstgawLYY9rb-WaklrW120rd-G2BKTCy7GshUkMVK76vCwcP3FjB4bjzpF-WAvFOzTJhQP75yl87xeTlVZkCeWk2qT0bYCeuGYnS7Pda89SqkBdGlEMtK9w"
USERNAME = os.getenv("USERNAME", "fre.e.d.e.washw.ortha@gmail.com")
