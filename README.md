# Telegram-бот: автопостинг новостей в канал

Бесплатный шаблон. Бот сам публикует свежие новости по вашей теме в Telegram-канал: по стране, региону, городу, теме или ключевым словам. Есть заголовок, краткая выжимка, ссылка на источник и хэштеги. Дубли из разных СМИ склеиваются.

Новости берутся из [Газетка API](https://news.scan-dish.tech): 783 источника в 15 странах (Россия, Украина, Казахстан, Узбекистан, Беларусь, Кыргызстан, Грузия, Армения, Молдова, Таджикистан, Азербайджан и др.), 64 региона, 61 тема. Ключ на 24 часа бесплатно.

**Сервер не нужен:** бот работает на GitHub Actions каждые 30 минут.

## Запуск за 5 минут

1. Нажмите **Use this template**, чтобы создать свою копию репозитория.
2. Создайте бота у [@BotFather](https://t.me/BotFather) и добавьте его администратором канала.
3. Получите API-ключ: https://news.scan-dish.tech/cabinet
4. В репозитории откройте **Settings → Secrets and variables → Actions**:
   - **Secrets:** `NEWS_API_KEY` и `TG_BOT_TOKEN`
   - **Variables:** `TG_CHAT_ID` (например `@my_channel`) и `NEWS_PARAMS` (см. ниже)
5. Откройте **Actions → post-news → Run workflow**. Первый запуск только запоминает текущие новости, чтобы не завалить канал. Дальше бот постит только новое.

## Примеры `NEWS_PARAMS`

| Канал | NEWS_PARAMS |
|---|---|
| Новости Казахстана | `country=KZ&dedup=true` |
| Экономика Узбекистана | `country=UZ&topic=economy&dedup=true` |
| Новости Татарстана | `country=RU&region=RU-TA&dedup=true` |
| Всё про ИИ на русском | `lang=ru&topic=tech/ai&dedup=true` |
| Только важное по СНГ | `country=KZ,UZ,KG,TJ&minImportance=7&dedup=true` |
| Курс валют, Россия | `country=RU&topic=economy/currency&dedup=true` |
| Без жёлтой прессы | `country=RU&tabloid=false&dedup=true` |

Все параметры описаны в [документации](https://news.scan-dish.tech/docs): регионы, темы, источники, языки, даты и важность.

## Запуск на своём сервере

```bash
export NEWS_API_KEY=... TG_BOT_TOKEN=... TG_CHAT_ID=@my_channel NEWS_PARAMS="country=KZ&dedup=true"
python3 bot.py   # повесьте в cron: */15 * * * *
```

Нужен только Python 3, без зависимостей.

## Без кода

Если нужно без кода, есть готовый workflow для n8n: [tg-autopost.json](https://github.com/Gnevilkoko/gazetka-news-api/tree/main/n8n).
Если нужен MCP-сервер для Claude или Cursor, смотрите [gazetka-news-api](https://github.com/Gnevilkoko/gazetka-news-api).

---

**English:** a zero-server Telegram news autoposting bot (GitHub Actions + [Gazetka News API](https://news.scan-dish.tech)). It filters by country, region, topic or keyword, merges duplicates and adds AI summaries. MIT license.

## Discord / Slack

Same idea for Discord and Slack: [discord-slack-news-bot](https://github.com/Gnevilkoko/discord-slack-news-bot).
Hourly headlines site with free RSS and widget: [CIS news today](https://gnevilkoko.github.io/cis-news-today/).
