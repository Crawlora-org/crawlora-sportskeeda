# Crawlora Sportskeeda API client for Java

The official Java client for Crawlora's hosted Sportskeeda API. It exposes 48 endpoints covering sports news, league schedules and standings, player profiles, and game wikis. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-sportskeeda</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-java-console) to get an API key.

```java
import net.crawlora.sportskeeda.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.wikiOptions(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Sportskeeda API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-sportskeeda/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-sportskeeda)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-java-api-docs)
