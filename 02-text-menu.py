# -*- coding: utf-8 -*-
# 02-text-menu.py — متن منوی اصلی، راهنما، حساب، دعوت، انتخاب زبان
# ویرایش این فایل وقتی: متن /start، راهنما، حساب کاربری، دعوت
# (بخشی از taskbot؛ کدش در namespace مشترک taskbot.py اجرا می‌شود — راهنما: PROJECT_GUIDE.md)

S.update({
    # ───────── Core screens ─────────
    "menu": (
        "<b>✦ {brand}</b>\n"
        "\n"
        "Hi {name}, what are we doing today?\n"
        "<blockquote>✧ Do tasks and earn Stars\n"
        "✧ Spend Stars to grow your channel or group</blockquote>",
        "<b>✦ {brand}</b>\n"
        "\n"
        "{name} جان سلام، امروز چه کار کنیم؟\n"
        "<blockquote>✧ تسک انجام بده و استارز جمع کن\n"
        "✧ با استارز، کانال یا گروهت رو رشد بده</blockquote>"),
    "hold_line": (
        "\n"
        "⏳ Pending: <code>{hold}</code>",
        "\n"
        "⏳ در انتظار: <code>{hold}</code>"),

    "help": (
        "<b>✦ Help</b>\n\n"
        "<b>Earn Stars</b>\n"
        "Open the task showcase, complete a membership or reaction task, then tap <b>Claim</b> under that post.\n"
        "<blockquote>Membership — {r_join} Stars\nReaction — {r_react} Stars</blockquote>\n"
        "<b>Place an order</b>\n"
        "Choose membership or reactions, add the bot as admin when requested, send the channel/post link, choose a quantity and confirm. The cost is shown before charging.\n\n"
        "<b>Referral</b>\n"
        "Invite friends with your personal link and earn {ref_join} Stars when they join, plus {ref_active} after they complete {ref_tasks} tasks.\n\n"
        "<b>Important</b>\n"
        "<blockquote>Rewards may be reversed if you leave the channel or remove your reaction within {hold_h} hours. Repeated violations can disable task access ({strike_limit} warnings).</blockquote>\n"
        "<i>Channel reactions are verified by the increase in the post's total reaction count, not by identifying each user. Telegram may deliver updates with a delay.</i>",
        "<b>✦ راهنما</b>\n\n"
        "<b>کسب استارز</b>\n"
        "وارد ویترین تسک‌ها شو، یک تسک عضویت یا ریکشن انجام بده و زیر همان پست روی <b>پاداش</b> بزن.\n"
        "<blockquote>عضویت — {r_join} استارز\nری‌اکشن — {r_react} استارز</blockquote>\n"
        "<b>ثبت سفارش</b>\n"
        "عضویت یا ریکشن را انتخاب کن، در صورت درخواست ربات را ادمین کن، لینک کانال یا پست را بفرست، تعداد را مشخص کن و سفارش را تأیید کن. هزینه قبل از پرداخت نمایش داده می‌شود.\n\n"
        "<b>دعوت دوستان</b>\n"
        "با لینک اختصاصی‌ات دوست دعوت کن؛ با ورود هر نفر {ref_join} استارز و پس از انجام {ref_tasks} تسک، {ref_active} استارز دیگر می‌گیری.\n\n"
        "<b>نکته مهم</b>\n"
        "<blockquote>اگر تا {hold_h} ساعت بعد از انجام تسک از کانال خارج شوی یا ریکشن را حذف کنی، پاداش برمی‌گردد. تکرار تخلف می‌تواند دسترسی تسک را بعد از {strike_limit} اخطار غیرفعال کند.</blockquote>\n"
        "<i>تأیید ریکشن کانال بر اساس افزایش تعداد کل ریکشن‌های پست است، نه شناسایی تک‌تک کاربران؛ ممکن است به‌روزرسانی تلگرام با تأخیر برسد.</i>"),

    "account": (
        "<b>✦ Account</b>\n"
        "<blockquote>Balance: <code>{points}</code> Stars{hold}\n"
        "Total earned: <code>{earned}</code>\n"
        "Friends invited: <code>{refs}</code> ({ref_active} active)\n"
        "Active orders: <code>{active}</code> of {max_active}\n"
        "Warnings: <code>{strikes}</code> of {strike_limit}</blockquote>",
        "<b>✦ حساب کاربری</b>\n"
        "<blockquote>موجودی: <code>{points}</code> استارز{hold}\n"
        "کل درآمد: <code>{earned}</code>\n"
        "دوستان دعوت‌شده: <code>{refs}</code> ({ref_active} فعال)\n"
        "سفارش‌های فعال: <code>{active}</code> از {max_active}\n"
        "اخطار: <code>{strikes}</code> از {strike_limit}</blockquote>"),

    "earn": (
        "<b>✦ Earn Stars</b>\n"
        "<blockquote>1. Pick a task in the channel\n"
        "2. Do it, then tap <b>Claim</b> under the same post\n"
        "3. The result shows up right here</blockquote>",
        "<b>✦ کسب استارز</b>\n"
        "<blockquote>۱. یک تسک از کانال انتخاب کن\n"
        "۲. انجامش بده و زیر همون پست روی «پاداش» بزن\n"
        "۳. نتیجه همین‌جا بهت اعلام می‌شه</blockquote>"),
    "earn_unset": (
        "<b>✦ Showcase not ready yet</b>\n"
        "Please check back soon.",
        "<b>✦ ویترین هنوز آماده نیست</b>\n"
        "کمی بعد دوباره سر بزن."),

    # ───────── Referral ─────────
    "ref": (
        "<b>✦ Invite friends</b>\n"
        "<blockquote>Your link\n"
        "{link}</blockquote>\n"
        "<blockquote>Every active friend = <code>{total}</code> Stars\n"
        "• Friend joins: <code>{join}</code>\n"
        "• Friend completes {tasks} tasks: <code>{active}</code></blockquote>\n"
        "<blockquote>Invited: <code>{count}</code> · Active: <code>{active_count}</code>\n"
        "Referral earnings: <code>{earned}</code> Stars</blockquote>{friends}{capnote}",
        "<b>✦ دعوت دوستان</b>\n"
        "<blockquote>لینک اختصاصی تو\n"
        "{link}</blockquote>\n"
        "<blockquote>به ازای هر دوست فعال <code>{total}</code> استارز می‌گیری\n"
        "• ورود دوستت: <code>{join}</code>\n"
        "• انجام {tasks} تسک توسط دوستت: <code>{active}</code></blockquote>\n"
        "<blockquote>دعوت‌شده: <code>{count}</code> · فعال: <code>{active_count}</code>\n"
        "درآمد دعوت: <code>{earned}</code> استارز</blockquote>{friends}{capnote}"),
    "ref_friends": ("\n\n<b>Latest referrals</b>\n<blockquote>{rows}</blockquote>",
                    "\n\n<b>آخرین دعوت‌ها</b>\n<blockquote>{rows}</blockquote>"),
    "ref_row": ("• {name} — {state}", "• {name} — {state}"),
    "ref_state_active": ("Active", "فعال"),
    "ref_state_progress": ("{n}/{total} tasks", "{n} از {total} تسک"),
    "ref_cap": ("\n\n<i>Today's join-reward cap has been reached. It resets tomorrow (UTC).</i>",
                "\n\n<i>سقف پاداش ورود برای امروز تکمیل شده است و فردا (به وقت UTC) دوباره فعال می‌شود.</i>"),
    "ref_link_missing": ("<i>The referral link is temporarily unavailable. Please try again shortly.</i>",
                         "<i>لینک دعوت الان در دسترس نیست. کمی بعد دوباره امتحان کن.</i>"),
    "n_ref_join": (
        "<b>✦ New referral</b>\n<blockquote>{name} joined with your link.\n<b>Reward:</b> <code>+{bonus}</code> Stars</blockquote>\n"
        "You will receive {active_bonus} more Stars once they complete {tasks} tasks.",
        "<b>✦ دعوت جدید</b>\n<blockquote>{name} با لینک تو وارد ربات شد.\n<b>پاداش:</b> <code>+{bonus}</code> استارز</blockquote>\n"
        "وقتی {tasks} تسک انجام بده، {active_bonus} استارز دیگه هم می‌گیری."),
    "n_ref_active": (
        "<b>✦ Referral activated</b>\n<blockquote>{name} completed {tasks} tasks.\n<b>Reward:</b> <code>+{bonus}</code> Stars</blockquote>",
        "<b>✦ دعوت فعال شد</b>\n<blockquote>{name} {tasks} تسک انجام داد.\n<b>پاداش:</b> <code>+{bonus}</code> استارز</blockquote>"),
})


# Shown to every new user, before a language is chosen: English first, then Persian.
LANG_PICK = ("<b>Choose your language⚙️</b>\n<i>Select the language the bot will use.</i>\n\n"
             + RLM + "<b>زبان خود را انتخاب کنید</b>\n" + RLM + "<i>زبان مورد استفاده‌ی ربات را انتخاب نمایید.</i>")
