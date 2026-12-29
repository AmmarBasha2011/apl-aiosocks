Last updated: 2026-12-12

# مكتبة aiosocks للغة APL

مكتبة aiosocks للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiosocks`.

## التثبيت

```
عمار مكتبة تحميل aiosocks
```

أو من داخل مشروعك:

```apl
استورد aiosocks
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiosocks`، فلازم تكون متسطبة:

```
pip install aiosocks
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 33، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوسوكس_إنشاء_كونيكتيون` | `aiosocks.create_connection` | دالة |
| `يوسوكس_افتح_كونيكتيون` | `aiosocks.open_connection` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول` | `aiosocks.protocols.BaseSocksProtocol` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_اقرأ_ريسبونس` | `aiosocks.protocols.BaseSocksProtocol.read_response` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_اكتب_ريكويست` | `aiosocks.protocols.BaseSocksProtocol.write_request` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_باوس_وريتينج` | `aiosocks.protocols.BaseSocksProtocol.pause_writing` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_بيانات_ريسيفيد` | `aiosocks.protocols.BaseSocksProtocol.data_received` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_ريسوم_وريتينج` | `aiosocks.protocols.BaseSocksProtocol.resume_writing` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_سوكس_ريكويست` | `aiosocks.protocols.BaseSocksProtocol.socks_request` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_كونيكتيون_لوست` | `aiosocks.protocols.BaseSocksProtocol.connection_lost` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_كونيكتيون_ماد` | `aiosocks.protocols.BaseSocksProtocol.connection_made` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_نيجوتيات` | `aiosocks.protocols.BaseSocksProtocol.negotiate` | دالة |
| `يوسوكس_بروتوكولس_أساس_سوكس_بروتوكول_يوف_ريسيفيد` | `aiosocks.protocols.BaseSocksProtocol.eof_received` | دالة |
| `يوسوكس_بروتوكولس_سوكس_4_بروتوكول` | `aiosocks.protocols.Socks4Protocol` | دالة |
| `يوسوكس_بروتوكولس_سوكس_4_بروتوكول_سوكس_ريكويست` | `aiosocks.protocols.Socks4Protocol.socks_request` | دالة |
| `يوسوكس_بروتوكولس_سوكس_5_بروتوكول` | `aiosocks.protocols.Socks5Protocol` | دالة |
| `يوسوكس_بروتوكولس_سوكس_5_بروتوكول_اقرأ_ادريس` | `aiosocks.protocols.Socks5Protocol.read_address` | دالة |
| `يوسوكس_بروتوكولس_سوكس_5_بروتوكول_اوثينتيكات` | `aiosocks.protocols.Socks5Protocol.authenticate` | دالة |
| `يوسوكس_بروتوكولس_سوكس_5_بروتوكول_بويلد_دست_ادريس` | `aiosocks.protocols.Socks5Protocol.build_dst_address` | دالة |
| `يوسوكس_بروتوكولس_سوكس_5_بروتوكول_سوكس_ريكويست` | `aiosocks.protocols.Socks5Protocol.socks_request` | دالة |
| `يوسوكس_تيست_وتيلس_فاك_سوكس_4_سرف` | `aiosocks.test_utils.FakeSocks4Srv` | دالة |
| `يوسوكس_تيست_وتيلس_فاك_سوكس_سرف` | `aiosocks.test_utils.FakeSocksSrv` | دالة |
| `يوسوكس_هيلبيرس_سوكس_4_ادر` | `aiosocks.helpers.Socks4Addr` | دالة |
| `يوسوكس_هيلبيرس_سوكس_4_اوث` | `aiosocks.helpers.Socks4Auth` | دالة |
| `يوسوكس_هيلبيرس_سوكس_5_ادر` | `aiosocks.helpers.Socks5Addr` | دالة |
| `يوسوكس_هيلبيرس_سوكس_5_اوث` | `aiosocks.helpers.Socks5Auth` | دالة |
| `يوسوكس_هيلبيرس_سوكس_ادر` | `aiosocks.helpers.SocksAddr` | دالة |
| `يوسوكس_يرورس_سوكس_خطأ` | `aiosocks.errors.SocksError` | دالة |
| `يوسوكس_يرورس_سوكس_كونيكتيون_خطأ` | `aiosocks.errors.SocksConnectionError` | دالة |
| `يوسوكس_يرورس_لوجين_اوثينتيكاتيون_فيليد` | `aiosocks.errors.LoginAuthenticationFailed` | دالة |
| `يوسوكس_يرورس_نو_اكسيبتابل_اوث_ميثودس` | `aiosocks.errors.NoAcceptableAuthMethods` | دالة |
| `يوسوكس_يرورس_ينفاليد_سيرفير_ريبلي` | `aiosocks.errors.InvalidServerReply` | دالة |
| `يوسوكس_يرورس_ينفاليد_سيرفير_فيرسيون` | `aiosocks.errors.InvalidServerVersion` | دالة |
| `يوسوكس_افتراضي_LIMIT` | `aiosocks.DEFAULT_LIMIT` | ثابت |
| `يوسوكس_بروتوكولس_افتراضي_LIMIT` | `aiosocks.protocols.DEFAULT_LIMIT` | ثابت |
| `يوسوكس_كونستانتس_NULL` | `aiosocks.constants.NULL` | ثابت |
| `يوسوكس_كونستانتس_RSV` | `aiosocks.constants.RSV` | ثابت |
| `يوسوكس_كونستانتس_SOCKS_CMD_BIND` | `aiosocks.constants.SOCKS_CMD_BIND` | ثابت |
| `يوسوكس_كونستانتس_SOCKS_CMD_UDP_اسوسيات` | `aiosocks.constants.SOCKS_CMD_UDP_ASSOCIATE` | ثابت |
| `يوسوكس_كونستانتس_SOCKS_CMD_كونيكت` | `aiosocks.constants.SOCKS_CMD_CONNECT` | ثابت |
| `يوسوكس_كونستانتس_SOCKS_VER4` | `aiosocks.constants.SOCKS_VER4` | ثابت |
| `يوسوكس_كونستانتس_SOCKS_VER5` | `aiosocks.constants.SOCKS_VER5` | ثابت |
| `يوسوكس_كونستانتس_سوكس4_جرانتيد` | `aiosocks.constants.SOCKS4_GRANTED` | ثابت |
| `يوسوكس_كونستانتس_سوكس5_ATYP_دومين` | `aiosocks.constants.SOCKS5_ATYP_DOMAIN` | ثابت |
| `يوسوكس_كونستانتس_سوكس5_AUTH_NO_اكسيبتابل_ميثودس` | `aiosocks.constants.SOCKS5_AUTH_NO_ACCEPTABLE_METHODS` | ثابت |
| `يوسوكس_كونستانتس_سوكس5_AUTH_UNAME_PWD` | `aiosocks.constants.SOCKS5_AUTH_UNAME_PWD` | ثابت |
| `يوسوكس_كونستانتس_سوكس5_AUTH_انونيماوس` | `aiosocks.constants.SOCKS5_AUTH_ANONYMOUS` | ثابت |
| `يوسوكس_كونستانتس_سوكس5_جرانتيد` | `aiosocks.constants.SOCKS5_GRANTED` | ثابت |
