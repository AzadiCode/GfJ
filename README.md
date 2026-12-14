# AZADI TaskBot V2

Telegram-first task exchange bot. The V2 runtime has no Mini App or Web App interface.

## Main user flows
- Earn Stars by completing membership and reaction tasks in the showcase.
- Place membership or reaction orders using Stars.
- Track orders, balance, pending rewards, referrals and account status.
- Administer users, orders, campaigns and payouts through the Telegram admin tools.

## Runtime
- Python + Flask webhook + MongoDB
- Telegram Bot API for membership checks and message handling
- Telethon helper account for live reaction monitoring (optional configuration, required for the corresponding live-monitor features)

## Run
Install `requirements.txt`, configure the environment variables documented in `V2_README_FA.txt`, then run:

```bash
gunicorn taskbot:app
```

`MONGO_URI` must point to persistent MongoDB in production. Without it, the project uses in-memory test storage and data is lost on restart.

## Project map
See `PROJECT_GUIDE.md` for the module map. Files under `09-miniapp-*` and `miniapp.html` are intentionally absent from V2.
