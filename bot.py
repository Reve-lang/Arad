import os
from pyrogram import Client, filters
from pyrogram.types import Message

# خواندن از متغیرهای محیطی Render (بدون مقدار پیش‌فرض)
api_id = int(os.environ["API_ID"])
api_hash = os.environ["API_HASH"]

app = Client("bslife_bot", api_id=api_id, api_hash=api_hash)

BOT_USERNAME = "BslifeBot"

MAX_PRICES = {
    'k': 3300, 'n': 0.25, 'u': 0.3, 'bo': 0.1,
    't': 0.1, 'li': 0.1, 'hed': 0.1, 'cel': 0.1,
    'm': 0.1, 'cba': 100, 'b3': 1, 'efs': 50,
    'fire': 50, 'spike': 500, 'hat': 400,
    'plasma': 2000, 'sol': 300, 'fish': 2000,
    'spidy': 450, 'fr': 3, 'fly': 1.5, 'bt': 1,
    'bs': 0.5, 'bi': 1, 'bm': 1, 'hug': 3.5,
    'sp': 80, 'z': 440, 'g': 430, 'sm': 450,
    'bot': 3, 'cm': 4, 'h': 1, 'sh': 2,
    'pun': 2, 'vip': 2800, 'tag': 100, 'fl': 1,
    'spin': 1300, 'cbb': 3000, 're': 550,
    'r': 14, 'e': 19, 'd': 3.5, 'cu': 3.5,
    'sl': 2.5, 'v': 1.5, 'orb': 300, 'rich': 320,
}

VALID_ITEMS = frozenset(MAX_PRICES.keys())

def parse_price_fast(price_str):
    if not price_str:
        return 0
    try:
        price_str = price_str.strip()
        if price_str[-1].lower() == 'k':
            return float(price_str[:-1].replace(',', '')) * 1000
        return float(price_str.replace(',', ''))
    except:
        return 0

def clean_item_fast(item_raw):
    return ''.join(c for c in item_raw if c.isalpha()).lower()

@app.on_message(filters.channel & filters.chat("bslifechat"))
async def handle_bslife_channel(client, message: Message):
    text = message.text
    if not text or '💰' not in text:
        return
    
    start_idx = text.find('💰')
    sale_part = text[start_idx:]
    
    s_idx = sale_part.find('s')
    if s_idx == -1:
        return
    
    colon_idx = sale_part.find(':', s_idx)
    if colon_idx == -1:
        return
    
    sale_code = sale_part[s_idx:colon_idx].strip()
    
    arrow_idx = sale_part.find('->', colon_idx)
    if arrow_idx == -1:
        return
    
    x_idx = sale_part.rfind('x', colon_idx, arrow_idx)
    if x_idx == -1:
        return
    
    item_raw = sale_part[colon_idx+1:x_idx].strip()
    item_name = clean_item_fast(item_raw)
    
    if not item_name or item_name not in VALID_ITEMS:
        return
    
    try:
        item_count_str = sale_part[x_idx+1:arrow_idx].strip()
        item_count = int(item_count_str)
        if item_count <= 0:
            return
    except ValueError:
        return
    
    price_part = sale_part[arrow_idx+2:].strip()
    price_str = price_part.split()[0] if price_part else ''
    total_price = parse_price_fast(price_str)
    
    if total_price <= 0:
        return
    
    unit_price = total_price / item_count
    
    if unit_price <= MAX_PRICES[item_name]:
        await client.send_message(BOT_USERNAME, sale_code)

@app.on_message(filters.user(BOT_USERNAME))
async def handle_bslife_bot(client, message: Message):
    try:
        if message.reply_markup:
            await message.click(0, 0)
    except Exception:
        pass

if __name__ == "__main__":
    print("🤖 ربات روشن شد!")
    app.run()
