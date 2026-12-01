# Smart Assistant Bot v2

## Setup
1. @BotFather: create bot -> token. `/mybots` -> Bot Settings -> **Business Mode ON**.
2. On Render set only `BOT_TOKEN`, `OWNER_ID`, `GEMINI_API_KEY`. Channels are set inside the bot: **/admin -> Force Join Channels** (bot must be admin in the channel).
3. `OWNER_ID` = your numeric id (@userinfobot). `GEMINI_API_KEY` = free key from aistudio.google.com/apikey.
4. Render -> Web Service -> Build `pip install -r requirements.txt` -> Start `python bot.py` -> add env vars.

## Users
/start -> join check -> loading animation -> menu:
- **Add My Personal Profile**: set info, custom replies, connect in Telegram Business (Premium). /on /off
- **Add My Group**: button adds the bot to a group as admin with the needed permissions.

Group commands (admins): /addfilter q | a, /delfilter, /filters, /ban, /unban, /kick, /mute 30m, /unmute, /warn (3 = 24h mute), /del, /pin, /setwelcome

## Owner
- `/update` then send a JSON file (see update_example.json; `version` must increase).
  All users get a notification and must press **Update** before using the bot.
- `/backup`, `/restore` (then send data.json), `/stats`. A backup is also sent to you every 24h.

## Important
Render free disk resets on every redeploy: after redeploying send `/restore` + your last backup.
Code (.py) changes are deployed through GitHub; /update changes texts, channels, blocked words, AI model.
