import pytest 
from appium import webdriver
from selenium.webdriver.common.by import By

def setup_module(module):
    desired_caps = {}
    # replace with path to .apk or .app file of the application under testing  
    driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps) 
    
    yield module, {'driver': driver}
      
def teardown_module(module):
    if 'driver' in locals():
        del locals()['driver']   # just to be sure this is a new instance. Normally it should not delete yet existing session        
        
@pytest.fixture(scope='session')            
def driver(request):    
    return request.config.cache.get('driver', None) 
      
def test_h1_historical_text(driver):
   # Find the element by its resource id and not full Id as it contains package name also     
   el = driver.find_element(By.ID, 'importButton')        
    assert any([elText == "LOAD DOCUMENT FROM A FILE" or 
                 elText == "LOAD DOCUMENTS FROM FILES" for elText in [t.strip() for t in el.text.split('\n')] ]) , \
                  f'Neither expected text found: actual texts {", ".join([t.strip() for t in el.text.split("\n")])} '
