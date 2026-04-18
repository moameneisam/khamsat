import requests
from bs4 import BeautifulSoup
import time
import json

# ==========================================
# 1. الإعدادات (تعديل القناة)
# ==========================================
TOKEN = "8067864144:AAHn6MS-y3xax7-3JnT_kX-mYsPqtwsVspo"
# حط يوزر القناة بـ @ (مثال: "@MyKhamsatChannel") أو الـ ID الرقمي
CHAT_ID = "@خمسات | قسم الطلبات الغير موجوده" 

URL = "https://khamsat.com/community/requests"
sent_links = set()
is_first_run = True 
session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Connection': 'keep-alive' 
})

def send_to_telegram(title, link):
    telegram_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    
    # تنسيق الرسالة للقناة
    message_text = (
        f"🎯 <b>طلب جديد: {title}</b>\n\n"
        f"🏅 <b>القسم:</b> طلبات الخدمات غير الموجودة\n"
        f"⏱ <b>توقيت النشر:</b> الآن\n"
        f"~~~~ <b>التفاصيل</b> ~~~~\n"
        f"يمكنك مراجعة التفاصيل كاملة وتقديم عرضك عبر الرابط بالأسفل.\n"
    )

    keyboard = {"inline_keyboard": [[{"text": "🌐 فتح الطلب في خمسات", "url": link}]]}

    payload = {
        "chat_id": CHAT_ID,
        "text": message_text,
        "parse_mode": "HTML",
        "reply_markup": json.dumps(keyboard)
    }
    
    try:
        requests.post(telegram_url, data=payload)
    except Exception as e:
        print(f"خطأ: {e}")

def check_khamsat():
    global sent_links, is_first_run
    try:
        response = session.get(URL, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        posts = soup.find_all('a', class_='ajaxbtn', href=lambda x: x and '/community/requests/' in x)[:5]
        
        if is_first_run:
            for post in posts:
                sent_links.add("https://khamsat.com" + post['href'])
            is_first_run = False 
            print("🚀 البوت متصل بالقناة وجاهز للعمل 24/7...")
            return 
            
        for post in reversed(posts):
            link = "https://khamsat.com" + post['href']
            title = post.get_text().strip()
            if link not in sent_links:
                send_to_telegram(title, link)
                sent_links.add(link)
                print(f"📡 نُشر في القناة: {title}")
    except:
        pass

while True:
    check_khamsat()
    time.sleep(20) # وقت فحص سريع ومناسب للسيرفرات