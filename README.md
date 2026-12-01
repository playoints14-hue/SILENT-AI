# Smart Assistant Bot v3

## Setup (Render)
1. @BotFather → your bot → **Bot Settings → Business Mode → ON** (এটা না করলে Telegram বলবে "This bot doesn't support Secretary Mode yet").
2. Render Environment: `BOT_TOKEN`, `OWNER_ID` + অন্তত একটি AI key: `GEMINI_API_KEY` (aistudio.google.com/apikey), `GROQ_API_KEY` (console.groq.com, ফ্রি), `OPENROUTER_API_KEY` (openrouter.ai, ফ্রি মডেল)। একাধিক দিলে একটা ফেইল করলে পরেরটা চলবে। চেক করতে বটে `/aitest`।
3. Build: `pip install -r requirements.txt` — Start: `python bot.py`
4. Keep-alive: bot নিজেই প্রতি ৫ মিনিটে নিজের `/health` পিং করে। বাড়তি নিরাপত্তার জন্য `.github/workflows/keepalive.yml` GitHub-এ দিন, অথবা `keep_alive.py` অন্য কোথাও চালান।

## দুই ভাবে ইনবক্স রিপ্লাই
- **Premium ইউজার:** Settings → Telegram Business → Chatbots → @botusername → "All private chats" + Reply to messages।
- **Premium ছাড়া ইউজার:** Personal Profile-এ থাকা 🔗 শেয়ার লিংক (`t.me/bot?start=c_<id>`) বায়ো/চ্যানেলে দিন। যে ঢুকবে বট তার সাথে ওই ইউজারের তথ্য দিয়ে কথা বলবে।

## Commands
/start, /on, /off, /admin, /update, /backup, /restore, /stats + group commands (আগের মতো)।
