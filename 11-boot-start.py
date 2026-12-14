# -*- coding: utf-8 -*-
# 11-boot-start.py — راه‌اندازی: setup()، اتصال userbot، اجرای برنامه
# ویرایش این فایل وقتی: دستورهای منوی تلگرام، شروع برنامه
# (بخشی از taskbot؛ کدش در namespace مشترک taskbot.py اجرا می‌شود — راهنما: PROJECT_GUIDE.md)

@app.get("/")
def index():
    return "ok"


def setup():
    bot_id()
    r = tg("setWebhook", url=f"{BASE_URL}/hook", secret_token=HOOK_SECRET,
           allowed_updates=["message", "callback_query", "message_reaction", "message_reaction_count"])
    commands = {
        "en": [("start", "Main menu"), ("gift", "Collect your daily gift"), ("top", "Weekly leaderboard"),
               ("invite", "Invite friends and earn"), ("language", "Change language"), ("help", "Help")],
        "fa": [("start", "منوی اصلی"), ("gift", "دریافت هدیه‌ی روزانه"), ("top", "جدول برترین‌های هفته"),
               ("invite", "دعوت از دوستان و دریافت پاداش"), ("language", "تغییر زبان"), ("help", "راهنما")],
    }
    as_json = lambda items: [{"command": c, "description": d} for c, d in items]
    tg("setMyCommands", commands=as_json(commands["en"]))                       # default (English)
    tg("setMyCommands", commands=as_json(commands["fa"]), language_code="fa")   # Persian clients
    # Telegram-only interface: keep the standard command menu; no Web App button is registered.
    menu_btn = {"type": "commands"}
    menu_result = tg("setChatMenuButton", menu_button=menu_btn)
    if not menu_result.get("ok"):
        log.warning("setChatMenuButton failed: %s", menu_result.get("description"))
    log.info("webhook: %s | version %s", r, VERSION)
    if TASKS_CHANNEL:
        log.info("TASKS_CHANNEL configured: %s", TASKS_CHANNEL)
    else:
        log.warning("TASKS_CHANNEL is not set; automatic publishing to the showcase channel is disabled")
    threading.Thread(target=worker, daemon=True).start()
    UB.start()


import userbot as _userbot_mod


UB = _userbot_mod.Manager(db, TG_API_ID, TG_API_HASH, SECRET_KEY, live_reaction_posts, on_reaction_count, userbot_notify)


setup()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
