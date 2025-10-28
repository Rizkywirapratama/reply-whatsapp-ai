import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


chrome_options = Options()

chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-notifications")
chrome_options.add_experimental_option("detach", True) 

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)



driver.get("https://web.whatsapp.com")
print("Silakan scan QR WhatsApp Web di browser yang terbuka...")
time.sleep(20)  

print("Bot aktif — coba kirim pesan di chat yang terbuka (test dulu).")

last_message = ""

def get_last_message_text():
    try:
       
        elems = driver.find_elements(By.CSS_SELECTOR, "div.message-in span.selectable-text, div.message-out span.selectable-text")
        if elems:
            return elems[-1].text.strip()
    except Exception as e:
        print("get_last_message_text error:", e)
    return ""

def send_reply_text(text):
    try:
        
        input_box = driver.find_element(By.CSS_SELECTOR, "div[contenteditable='true'][data-tab='10']")
        input_box.click()
        input_box.send_keys(text)
        input_box.send_keys(Keys.ENTER)
        return True
    except Exception as e:
        print("send_reply_text error:", e)
        return False

def generate_reply(msg):
    
    return "Pesan diterima: " + msg

try:
    while True:
        msg = get_last_message_text()
        if msg and msg != last_message:
            print("Pesan baru:", msg)
            last_message = msg

            reply = generate_reply(msg)
            # delay natural sebelum mengirim
            time.sleep(min(1 + len(reply)*0.01, 3))
            ok = send_reply_text(reply)
            print("Dikirim:", ok, "->", reply)

        time.sleep(2)
except KeyboardInterrupt:
    print("Stopped by user")
finally:
    # jangan driver.quit() jika ingin jendela chrome tetap terbuka karena detach=True
    pass
