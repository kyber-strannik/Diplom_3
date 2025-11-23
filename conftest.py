import pytest
import random
import requests
from selenium import webdriver
import requests
import urls


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser_name = request.param
    if browser_name == 'chrome':        
        driver = webdriver.Chrome()# дописать опции 
    elif browser_name == 'firefox':
        driver = webdriver.Firefox()# дописать опции 
    driver.maximize_window()
    driver.get(urls.BASE_URL)
    yield driver
    driver.quit()
    
@pytest.fixture()
def create_and_delete_user():
    email = f"user{random.randint(10000, 99999)}@mail.ru"
    password = f"password{random.randint(100, 999)}"
    name = f"name{random.randint(100, 999)}"
    json = {
        "email": email,
        "password": password,
        "name": name
    }
    response = requests.post(url=urls.REGISTRATION_URL, json=json)
    headers = {"Authorization": response.json()["accessToken"]}       
    yield json    
    requests.delete(url=urls.USER_URL, json=json, headers=headers)
