# crawlora-sportskeeda — Sportskeeda API client for Python

Python client for Crawlora's hosted Sportskeeda API. It exposes 48 API endpoints covering sports news, league schedules and standings, player profiles, and game wikis. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-python-homepage); the package does not run a browser or scrape
Sportskeeda locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Sportskeeda or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-python-pricing)

## Install

```sh
python -m pip install crawlora-sportskeeda
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_sportskeeda import SportskeedaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SportskeedaClient(api_key=api_key) as client:
    result_1 = client.wiki_options()
    print(result_1)
    result_2 = client.quiz_categories()
    print(result_2)
```

The package also exports `Client` as an alias for `SportskeedaClient`. Operation
methods are available directly in snake_case and through the `sportskeeda`
group. The async package client is `AsyncSportskeedaClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-sportskeeda/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-sportskeeda/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_sportskeeda import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.wiki_options()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-sportskeeda/blob/main/examples/python.py) for a complete usage example.

## Supported Sportskeeda API endpoints

This package exposes every route below through direct snake_case methods and the `sportskeeda` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-sportskeeda/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/sportskeeda/article` | `sportskeeda-article` | Get a Sportskeeda article |
| `GET` | `/sportskeeda/author` | `sportskeeda-author` | Get a Sportskeeda author profile |
| `GET` | `/sportskeeda/college-basketball-schedule` | `sportskeeda-college-basketball-schedule` | Get Sportskeeda college basketball games for a date |
| `GET` | `/sportskeeda/college-basketball-schedule-options` | `sportskeeda-college-basketball-schedule-options` | Discover college basketball schedule seasons and date window |
| `GET` | `/sportskeeda/cricket-commentary` | `sportskeeda-cricket-commentary` | Get Sportskeeda cricket ball-by-ball commentary |
| `GET` | `/sportskeeda/cricket-match` | `sportskeeda-cricket-match` | Get a Sportskeeda cricket match center |
| `GET` | `/sportskeeda/depth-chart` | `sportskeeda-depth-chart` | Get the NFL depth chart for all teams |
| `GET` | `/sportskeeda/draft-picks` | `sportskeeda-draft-picks` | Get all historical NFL team draft picks from Sportskeeda |
| `GET` | `/sportskeeda/draft-picks-options` | `sportskeeda-draft-picks-options` | Discover an NFL team's complete Sportskeeda draft filters |
| `GET` | `/sportskeeda/event-calendar` | `sportskeeda-event-calendar` | Get Sportskeeda regional sports calendar events |
| `GET` | `/sportskeeda/event-calendar-options` | `sportskeeda-event-calendar-options` | Discover Sportskeeda calendar regions, sports, and months |
| `GET` | `/sportskeeda/feed` | `sportskeeda-feed` | Get articles from a Sportskeeda section or topic |
| `GET` | `/sportskeeda/football-data` | `sportskeeda-football-data` | Get football fixtures and standings |
| `GET` | `/sportskeeda/football-options` | `sportskeeda-football-options` | Discover football tournaments and matchdays |
| `GET` | `/sportskeeda/guessing-game` | `sportskeeda-guessing-game` | Get a Sportskeeda daily guessing-game puzzle |
| `GET` | `/sportskeeda/guessing-game-entities` | `sportskeeda-guessing-game-entities` | List players for a Sportskeeda guessing game |
| `GET` | `/sportskeeda/guessing-games` | `sportskeeda-guessing-games` | List Sportskeeda player-guessing games |
| `GET` | `/sportskeeda/nba-queries` | `sportskeeda-nba-queries` | List Sportskeeda NBA player query pages |
| `GET` | `/sportskeeda/news` | `sportskeeda-news` | Get Sportskeeda's latest news |
| `GET` | `/sportskeeda/page-data` | `sportskeeda-page-data` | Get Sportskeeda structured sports tables |
| `GET` | `/sportskeeda/page-options` | `sportskeeda-page-options` | Discover Sportskeeda page menus and filters |
| `GET` | `/sportskeeda/player-stats` | `sportskeeda-player-stats` | Get NFL or NBA player season stats across event phases |
| `GET` | `/sportskeeda/profile` | `sportskeeda-profile` | Get a Sportskeeda player or team profile |
| `GET` | `/sportskeeda/quiz` | `sportskeeda-quiz` | Get a Sportskeeda quiz definition |
| `GET` | `/sportskeeda/quiz-categories` | `sportskeeda-quiz-categories` | List current Sportskeeda quiz categories |
| `GET` | `/sportskeeda/quizzes` | `sportskeeda-quizzes` | List quizzes in a Sportskeeda category |
| `GET` | `/sportskeeda/salary-cap` | `sportskeeda-salary-cap` | Get NFL team salary-cap figures from Sportskeeda |
| `GET` | `/sportskeeda/schedule` | `sportskeeda-schedule` | Get Sportskeeda fixtures and results |
| `GET` | `/sportskeeda/sections` | `sportskeeda-sections` | Discover Sportskeeda sections and topics |
| `GET` | `/sportskeeda/sitemap-items` | `sportskeeda-sitemap-items` | Page through a Sportskeeda sitemap |
| `GET` | `/sportskeeda/sitemaps` | `sportskeeda-sitemaps` | Discover Sportskeeda sitemap sources |
| `GET` | `/sportskeeda/standings` | `sportskeeda-standings` | Get Sportskeeda standings or rankings |
| `GET` | `/sportskeeda/standings-options` | `sportskeeda-standings-options` | Discover Sportskeeda college standings seasons and conferences |
| `GET` | `/sportskeeda/taxonomy-search` | `sportskeeda-taxonomy-search` | Search Sportskeeda categories and entities |
| `GET` | `/sportskeeda/topic` | `sportskeeda-topic` | Get a Sportskeeda topic or entity overview's full content |
| `GET` | `/sportskeeda/trade-values` | `sportskeeda-trade-values` | Get NFL redraft or dynasty trade values |
| `GET` | `/sportskeeda/transactions` | `sportskeeda-transactions` | Get complete monthly NFL league or team transactions |
| `GET` | `/sportskeeda/transactions-options` | `sportskeeda-transactions-options` | List NFL transaction seasons, months and team slugs |
| `GET` | `/sportskeeda/video` | `sportskeeda-video` | Get Sportskeeda video metadata |
| `GET` | `/sportskeeda/videos` | `sportskeeda-videos` | List Sportskeeda videos and channels |
| `GET` | `/sportskeeda/wiki-activity` | `sportskeeda-wiki-activity` | List accepted edits for a Sportskeeda Wiki page |
| `GET` | `/sportskeeda/wiki-article` | `sportskeeda-wiki-article` | Get a Sportskeeda Wiki article |
| `GET` | `/sportskeeda/wiki-categories` | `sportskeeda-wiki-categories` | List Sportskeeda Wiki categories |
| `GET` | `/sportskeeda/wiki-contributors` | `sportskeeda-wiki-contributors` | List contributors to a Sportskeeda Wiki page |
| `GET` | `/sportskeeda/wiki-issues` | `sportskeeda-wiki-issues` | List reported issues for a Sportskeeda Wiki page |
| `GET` | `/sportskeeda/wiki-options` | `sportskeeda-wiki-options` | List Sportskeeda Wiki projects |
| `GET` | `/sportskeeda/wiki-pages` | `sportskeeda-wiki-pages` | Search and paginate Sportskeeda Wiki pages |
| `GET` | `/sportskeeda/wiki-summary` | `sportskeeda-wiki-summary` | Get community counts for a Sportskeeda Wiki page |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
