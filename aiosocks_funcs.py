"""مولّد تلقائياً — مكتبة aiosocks لـ APL.

مكتبة aiosocks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiosocks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOSOCKS_FUNCS = {
    "يوسوكس_إنشاء_كونيكتيون": "aiosocks.create_connection",
    "يوسوكس_افتح_كونيكتيون": "aiosocks.open_connection",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول": "aiosocks.protocols.BaseSocksProtocol",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_اقرأ_ريسبونس": "aiosocks.protocols.BaseSocksProtocol.read_response",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_اكتب_ريكويست": "aiosocks.protocols.BaseSocksProtocol.write_request",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_باوس_وريتينج": "aiosocks.protocols.BaseSocksProtocol.pause_writing",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_بيانات_ريسيفيد": "aiosocks.protocols.BaseSocksProtocol.data_received",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_ريسوم_وريتينج": "aiosocks.protocols.BaseSocksProtocol.resume_writing",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_سوكس_ريكويست": "aiosocks.protocols.BaseSocksProtocol.socks_request",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_كونيكتيون_لوست": "aiosocks.protocols.BaseSocksProtocol.connection_lost",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_كونيكتيون_ماد": "aiosocks.protocols.BaseSocksProtocol.connection_made",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_نيجوتيات": "aiosocks.protocols.BaseSocksProtocol.negotiate",
    "يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_يوف_ريسيفيد": "aiosocks.protocols.BaseSocksProtocol.eof_received",
    "يوسوكس_بروتوكولس_سوكس_4_بروتوكول": "aiosocks.protocols.Socks4Protocol",
    "يوسوكس_بروتوكولس_سوكس_4_بروتوكول_سوكس_ريكويست": "aiosocks.protocols.Socks4Protocol.socks_request",
    "يوسوكس_بروتوكولس_سوكس_5_بروتوكول": "aiosocks.protocols.Socks5Protocol",
    "يوسوكس_بروتوكولس_سوكس_5_بروتوكول_اقرأ_ادريس": "aiosocks.protocols.Socks5Protocol.read_address",
    "يوسوكس_بروتوكولس_سوكس_5_بروتوكول_اوثينتيكات": "aiosocks.protocols.Socks5Protocol.authenticate",
    "يوسوكس_بروتوكولس_سوكس_5_بروتوكول_بويلد_دست_ادريس": "aiosocks.protocols.Socks5Protocol.build_dst_address",
    "يوسوكس_بروتوكولس_سوكس_5_بروتوكول_سوكس_ريكويست": "aiosocks.protocols.Socks5Protocol.socks_request",
    "يوسوكس_تيست_وتيلس_فاك_سوكس_4_سرف": "aiosocks.test_utils.FakeSocks4Srv",
    "يوسوكس_تيست_وتيلس_فاك_سوكس_سرف": "aiosocks.test_utils.FakeSocksSrv",
    "يوسوكس_هيلبيرس_سوكس_4_ادر": "aiosocks.helpers.Socks4Addr",
    "يوسوكس_هيلبيرس_سوكس_4_اوث": "aiosocks.helpers.Socks4Auth",
    "يوسوكس_هيلبيرس_سوكس_5_ادر": "aiosocks.helpers.Socks5Addr",
    "يوسوكس_هيلبيرس_سوكس_5_اوث": "aiosocks.helpers.Socks5Auth",
    "يوسوكس_هيلبيرس_سوكس_ادر": "aiosocks.helpers.SocksAddr",
    "يوسوكس_يرورس_سوكس_خطأ": "aiosocks.errors.SocksError",
    "يوسوكس_يرورس_سوكس_كونيكتيون_خطأ": "aiosocks.errors.SocksConnectionError",
    "يوسوكس_يرورس_لوجين_اوثينتيكاتيون_فيليد": "aiosocks.errors.LoginAuthenticationFailed",
    "يوسوكس_يرورس_نو_اكسيبتابل_اوث_ميثودس": "aiosocks.errors.NoAcceptableAuthMethods",
    "يوسوكس_يرورس_ينفاليد_سيرفير_ريبلي": "aiosocks.errors.InvalidServerReply",
    "يوسوكس_يرورس_ينفاليد_سيرفير_فيرسيون": "aiosocks.errors.InvalidServerVersion",
}

AIOSOCKS_CONSTS = {
    "يوسوكس_افتراضي_LIMIT": "aiosocks.DEFAULT_LIMIT",
    "يوسوكس_بروتوكولس_افتراضي_LIMIT": "aiosocks.protocols.DEFAULT_LIMIT",
    "يوسوكس_كونستانتس_NULL": "aiosocks.constants.NULL",
    "يوسوكس_كونستانتس_RSV": "aiosocks.constants.RSV",
    "يوسوكس_كونستانتس_SOCKS_CMD_BIND": "aiosocks.constants.SOCKS_CMD_BIND",
    "يوسوكس_كونستانتس_SOCKS_CMD_UDP_اسوسيات": "aiosocks.constants.SOCKS_CMD_UDP_ASSOCIATE",
    "يوسوكس_كونستانتس_SOCKS_CMD_كونيكت": "aiosocks.constants.SOCKS_CMD_CONNECT",
    "يوسوكس_كونستانتس_SOCKS_VER4": "aiosocks.constants.SOCKS_VER4",
    "يوسوكس_كونستانتس_SOCKS_VER5": "aiosocks.constants.SOCKS_VER5",
    "يوسوكس_كونستانتس_سوكس4_جرانتيد": "aiosocks.constants.SOCKS4_GRANTED",
    "يوسوكس_كونستانتس_سوكس5_ATYP_دومين": "aiosocks.constants.SOCKS5_ATYP_DOMAIN",
    "يوسوكس_كونستانتس_سوكس5_AUTH_NO_اكسيبتابل_ميثودس": "aiosocks.constants.SOCKS5_AUTH_NO_ACCEPTABLE_METHODS",
    "يوسوكس_كونستانتس_سوكس5_AUTH_UNAME_PWD": "aiosocks.constants.SOCKS5_AUTH_UNAME_PWD",
    "يوسوكس_كونستانتس_سوكس5_AUTH_انونيماوس": "aiosocks.constants.SOCKS5_AUTH_ANONYMOUS",
    "يوسوكس_كونستانتس_سوكس5_جرانتيد": "aiosocks.constants.SOCKS5_GRANTED",
}

IMPORT_MODULES = ['aiosocks', 'aiosocks.constants', 'aiosocks.errors', 'aiosocks.helpers', 'aiosocks.protocols', 'aiosocks.test_utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiosocks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOSOCKS_HELP = [
    "# aiosocks - مكتبة aiosocks للغة APL",
]

_AIOSOCKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiosocks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOSOCKS_CONSTS:
        return AIOSOCKS_CONSTS[word]
    if word in AIOSOCKS_FUNCS:
        return AIOSOCKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOSOCKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOSOCKS_TOKEN.sub(_aiosocks_replace, text)
