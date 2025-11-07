from selenium import webdriver
from selenium.webdriver.common.by import By
import undetected_chromedriver as uc
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
import random

# راه‌اندازی مرورگر

print('chrome start')
driver = uc.Chrome()
# driver.get('https://www.google.com/')
print('success')

# باز کردن صفحه اصلی یوتیوب
time.sleep(random.uniform(3, 5)) # standby
youtube_home_url = "https://www.youtube.com/"
driver.get(youtube_home_url)
print('we are in youtube')

try:
    accept_button = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//button[@class="yt-spec-button-shape-next yt-spec-button-shape-next--filled yt-spec-button-shape-next--mono yt-spec-button-shape-next--size-m yt-spec-button-shape-next--enable-backdrop-filter-experiment"]'))) #  عبور از کوکی سایت
    accept_button.click()
    time.sleep(random.uniform(0.1, 2.5))
    print("cookie : it's ok ")
except Exception as e:
    print(f"Error clicking cookie button: {e}")

try:
    print('finding search-bar')
    search_bar = WebDriverWait(driver, 25).until(EC.element_to_be_clickable((By.NAME, 'search_query')))
    print('search-bar find it')
    
    print('start to write name of channel')
    channel_name = 'Coin Bureau Trading'
    # slow type
    for char in channel_name:
        search_bar.send_keys(char)
        time.sleep(random.uniform(0.1, 0.3))
        
    time.sleep(random.uniform(1.9, 3.4))
    print('finished the name of channel')
    
    print('search button')
    search_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH,'//button[@class="ytSearchboxComponentSearchButton ytSearchboxComponentSearchButtonDark"]')))
    search_btn.click()
    time.sleep(random.uniform(3, 5))
    
    # وارد شدن به چنل یوتیوب
    try:
        channel_link = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//a[@id="main-link"]')))
        channel_link.click()
        print(f"we enter the channel")
        time.sleep(random.uniform(3, 5))
        driver.execute_script('window.scrollTo(0,400)')
        time.sleep(random.uniform(1, 2))

        
        print("entering the videos tab")
        videos_tab = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="title-text"]/a')))
        videos_tab.click()
        print("we are in a videos tab")
        time.sleep(random.uniform(4, 5.3))
        print('searching for last video of channel')
                
        #پیدا کردن اخرین ویدیو اپلود شده         
        try:
             first_video_element = WebDriverWait(driver, 25).until(EC.presence_of_element_located((By.CSS_SELECTOR, '#contents > ytd-rich-item-renderer:nth-child(1)')))
             last_video_link = first_video_element.find_element(By.CSS_SELECTOR, '#thumbnail')
             
             last_video_title = first_video_element.find_element(By.CSS_SELECTOR, '#video-title')
             print(f"success. title : {last_video_title}")
             
             last_video_link.click()
             print('loading the last video')
             time.sleep(random.uniform(5, 7)) 
                    
        except Exception as e:
          print(f"Error in first video element: {e}")
        
    except Exception as e:  
        print(f"Error in videos_tab: {e}")

    
except Exception as e:  
    print(f"Error in search-bar: {e}")


input('enter to close')
driver.quit()
print('closed')

