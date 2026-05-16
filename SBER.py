import requests

# ========== НАСТРОЙКИ (ЗАМЕНИ НА СВОИ) ==========
TELEGRAM_TOKEN = "8794337951:ТВОЙ_ПОЛНЫЙ_ТОКЕН"  # Полный токен
CHAT_ID = "5123456789"  # Твой личный ID (число)
PRICE_THRESHOLD = 230  # Порог цены для уведомления
# ================================================

def send_telegram(message):
    """Отправляет сообщение в Telegram"""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': message,
        'parse_mode': 'HTML'
    }
    try:
        response = requests.post(url, json=payload)
        return response.ok
    except Exception as e:
        print(f"Ошибка отправки: {e}")
        return False

def get_sber_price():
    """Получает текущую цену Сбера с биржи"""
    url = "https://iss.moex.com/iss/engines/stock/markets/shares/boards/TQBR/securities/SBER.json"
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        
        marketdata = data.get('marketdata', {}).get('data', [])
        if marketdata and len(marketdata) > 0:
            last_price = marketdata[0][12]
            return float(last_price) if last_price else 0
        return 0
    except Exception as e:
        print(f"Ошибка получения цены: {e}")
        return 0

# ========== ОСНОВНАЯ ЛОГИКА ==========
print("🚀 Бот запущен на PythonAnywhere...")

# Получаем цену
current_price = get_sber_price()

if current_price > 0:
    print(f"💰 Текущая цена Сбера: {current_price} руб.")
    
    if current_price > PRICE_THRESHOLD:
        message = f"""
🚨 <b>СБЕР ПРЕВЫСИЛ ПОРОГ!</b>

💰 Цена: {current_price} руб.
🎯 Порог: {PRICE_THRESHOLD} руб.

⚡️ Пора обратить внимание!
        """
        if send_telegram(message):
            print("✅ Уведомление отправлено в Telegram")
        else:
            print("❌ Не удалось отправить уведомление")
    else:
        print(f"✅ Цена ({current_price}) ниже порога ({PRICE_THRESHOLD})")
        # Можно отправить тихое уведомление для проверки работоспособности
        # send_telegram(f"Бот работает. Цена Сбера: {current_price} руб.")
else:
    print("❌ Не удалось получить цену")

print("🏁 Работа завершена")