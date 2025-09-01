import asyncio
import logging

from aiogram import  Dispatcher

from handlers.echo import router
from handlers.start import start_router
from keyboards.menu_keyboard import menu
from keyboards.kurslar_keyboard import kurs
from handlers.kurslar import kurslar_router
from handlers.dasturlash import dasturlash_router
from keyboards.dasturlash_keyboard import dasturlash
from handlers.web import web_router
from keyboards.web_keyboard import web
from handlers.dizayn import dizayn_router
from keyboards.dizayn_keyboard import dizayn
from handlers.frontend import frontend_router
from handlers.backend import back_router
from keyboards.frontend_keyboard import frontend_keyboard
from handlers.signup import signup_router
from handlers.mobile import mobile_router
from handlers.desktop import desktop_router
from handlers.animation import animation_router
from handlers.webd import webd_router
from handlers.threed import threed_router



from loader import bot,  db

logger = logging.getLogger(__name__)


async def main():
    logging.basicConfig(
        level=logging.INFO,
       
    )

    logger.info("Starting bot")


    dp: Dispatcher = Dispatcher()

    dp.include_routers(
        animation_router,
        threed_router,
        webd_router,
        desktop_router,
        mobile_router,
        frontend_router,
        signup_router,
        back_router,
        start_router,
        kurslar_router,
        dasturlash_router,
        web_router,
        dizayn_router,
        router
    )



        
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot stopped")
