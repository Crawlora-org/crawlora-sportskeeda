# Sportskeeda API endpoint reference and client usage

This reference lists all 48 public Sportskeeda API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/sportskeeda`, `crawlora-sportskeeda`, and `crawlora-sportskeeda` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Sportskeeda locally; Crawlora is independent from and not endorsed by Sportskeeda or its owners.

The package tracks the public API contract revision `sha256:aba8a8f4e28d6c9ea832ac949397670c9da7ce1d8479a235c73f5d66e10cff9c` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `sportskeeda`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `article` | `article` | `sportskeeda.article` | `GET /sportskeeda/article` | `slug` (query, optional), `url` (query, optional) | Get a Sportskeeda article |
| `author` | `author` | `sportskeeda.author` | `GET /sportskeeda/author` | `slug` (query, optional), `url` (query, optional) | Get a Sportskeeda author profile |
| `collegeBasketballSchedule` | `college_basketball_schedule` | `sportskeeda.college_basketball_schedule` | `GET /sportskeeda/college-basketball-schedule` | `date` (query, required), `season` (query, required) | Get Sportskeeda college basketball games for a date |
| `collegeBasketballScheduleOptions` | `college_basketball_schedule_options` | `sportskeeda.college_basketball_schedule_options` | `GET /sportskeeda/college-basketball-schedule-options` | `season` (query, optional) | Discover college basketball schedule seasons and date window |
| `cricketCommentary` | `cricket_commentary` | `sportskeeda.cricket_commentary` | `GET /sportskeeda/cricket-commentary` | `slug` (query, required), `cursor` (query, optional), `language` (query, optional; values: `en`, `hi`, `ta`, `te`, `bho`) | Get Sportskeeda cricket ball-by-ball commentary |
| `cricketMatch` | `cricket_match` | `sportskeeda.cricket_match` | `GET /sportskeeda/cricket-match` | `slug` (query, required) | Get a Sportskeeda cricket match center |
| `depthChart` | `depth_chart` | `sportskeeda.depth_chart` | `GET /sportskeeda/depth-chart` | `slug` (query, required; values: `nfl/depth-chart`) | Get the NFL depth chart for all teams |
| `draftPicks` | `draft_picks` | `sportskeeda.draft_picks` | `GET /sportskeeda/draft-picks` | `slug` (query, required), `year` (query, optional), `round` (query, optional), `position` (query, optional), `q` (query, optional), `page` (query, optional), `per_page` (query, optional) | Get all historical NFL team draft picks from Sportskeeda |
| `draftPicksOptions` | `draft_picks_options` | `sportskeeda.draft_picks_options` | `GET /sportskeeda/draft-picks-options` | `slug` (query, required) | Discover an NFL team's complete Sportskeeda draft filters |
| `eventCalendar` | `event_calendar` | `sportskeeda.event_calendar` | `GET /sportskeeda/event-calendar` | `region` (query, optional; values: `us`, `india`), `sport` (query, optional; values: `NFL`, `Football`, `MLB`, `College Football`, `NBA`, `College Basketball`, `NHL`, `WNBA`, `Golf`, `Tennis`, `NASCAR`, `WWE`, `Boxing`, `UFC`, `MMA`, `Formula 1`, `College Baseball`, `IndyCar`, `AEW`, `MotoGP`, `Wrestling`, `Cricket`, `Table Tennis`, `Chess`, `Kabaddi`, `Hockey`, `Badminton`, `Athletics`), `month` (query, optional; values: `2026-09`, `2026-10`, `2026-11`, `2026-12`), `start_date` (query, optional), `end_date` (query, optional) | Get Sportskeeda regional sports calendar events |
| `eventCalendarOptions` | `event_calendar_options` | `sportskeeda.event_calendar_options` | `GET /sportskeeda/event-calendar-options` | — | Discover Sportskeeda calendar regions, sports, and months |
| `feed` | `feed` | `sportskeeda.feed` | `GET /sportskeeda/feed` | `slug` (query, required), `page` (query, optional) | Get articles from a Sportskeeda section or topic |
| `footballData` | `football_data` | `sportskeeda.football_data` | `GET /sportskeeda/football-data` | `event` (query, required), `matchday` (query, optional) | Get football fixtures and standings |
| `footballOptions` | `football_options` | `sportskeeda.football_options` | `GET /sportskeeda/football-options` | `event` (query, optional) | Discover football tournaments and matchdays |
| `guessingGame` | `guessing_game` | `sportskeeda.guessing_game` | `GET /sportskeeda/guessing-game` | `slug` (query, required; values: `wwe/brainbuster-wwe-player-guessing-game`, `nfl/gridle-nfl-player-guessing-game`), `date` (query, required) | Get a Sportskeeda daily guessing-game puzzle |
| `guessingGameEntities` | `guessing_game_entities` | `sportskeeda.guessing_game_entities` | `GET /sportskeeda/guessing-game-entities` | `slug` (query, required; values: `wwe/brainbuster-wwe-player-guessing-game`, `nfl/gridle-nfl-player-guessing-game`) | List players for a Sportskeeda guessing game |
| `guessingGames` | `guessing_games` | `sportskeeda.guessing_games` | `GET /sportskeeda/guessing-games` | — | List Sportskeeda player-guessing games |
| `nbaQueries` | `nba_queries` | `sportskeeda.nba_queries` | `GET /sportskeeda/nba-queries` | `category` (query, optional; values: `player-stat`, `player-vs-team`), `offset` (query, optional), `limit` (query, optional) | List Sportskeeda NBA player query pages |
| `news` | `news` | `sportskeeda.news` | `GET /sportskeeda/news` | — | Get Sportskeeda's latest news |
| `pageData` | `page_data` | `sportskeeda.page_data` | `GET /sportskeeda/page-data` | `slug` (query, required), `season` (query, optional), `type` (query, optional), `conference` (query, optional; values: `all-conferences`, `all-fbs-i-a`, `atlantic-coast`, `big-ten`, `mid-american`, `pac-12`, `southeastern`, `independents-fbs`, `big-12`, `conference-usa`, `mountain-west`, `sun-belt`, `aac`, `all-fcs-i-aa`, `big-sky`, `missouri-valley`, `ivy-league`, `mid-eastern-athletic`, `ohio-valley`, `patriot-league`, `pioneer-league`, `southern`, `southland`, `swac`, `northeast`, `independents-fcs`, `big-south`, `caa`, `united-athletic`) | Get Sportskeeda structured sports tables |
| `pageOptions` | `page_options` | `sportskeeda.page_options` | `GET /sportskeeda/page-options` | `slug` (query, required) | Discover Sportskeeda page menus and filters |
| `playerStats` | `player_stats` | `sportskeeda.player_stats` | `GET /sportskeeda/player-stats` | `slug` (query, required), `event_type` (query, optional; values: `0`, `1`, `2`, `3`) | Get NFL or NBA player season stats across event phases |
| `profile` | `profile` | `sportskeeda.profile` | `GET /sportskeeda/profile` | `slug` (query, required) | Get a Sportskeeda player or team profile |
| `quiz` | `quiz` | `sportskeeda.quiz` | `GET /sportskeeda/quiz` | `slug` (query, required) | Get a Sportskeeda quiz definition |
| `quizCategories` | `quiz_categories` | `sportskeeda.quiz_categories` | `GET /sportskeeda/quiz-categories` | — | List current Sportskeeda quiz categories |
| `quizzes` | `quizzes` | `sportskeeda.quizzes` | `GET /sportskeeda/quizzes` | `slug` (query, required; values: `anime/quiz`, `cricket/quiz`, `daily-soaps/quiz`, `esports/quiz`, `fortnite/quiz`, `minecraft/quiz`, `movies/quiz`, `pokemon/quiz`, `shows/quiz`, `tennis/quiz`, `wwe/quiz`) | List quizzes in a Sportskeeda category |
| `salaryCap` | `salary_cap` | `sportskeeda.salary_cap` | `GET /sportskeeda/salary-cap` | `slug` (query, required), `q` (query, optional), `sort_by` (query, optional; values: `player`, `cap_number`, `cut_pre_june_1_dead_money`, `cut_pre_june_1_cap_saving`, `cut_post_june_1_dead_money`, `cut_post_june_1_cap_saving`, `trade_pre_june_1_dead_money`, `trade_pre_june_1_cap_saving`, `trade_post_june_1_dead_money`, `trade_post_june_1_cap_saving`, `restructure_cap_saving`, `extension_cap_saving`), `order` (query, optional; values: `asc`, `desc`) | Get NFL team salary-cap figures from Sportskeeda |
| `schedule` | `schedule` | `sportskeeda.schedule` | `GET /sportskeeda/schedule` | `slug` (query, required) | Get Sportskeeda fixtures and results |
| `sections` | `sections` | `sportskeeda.sections` | `GET /sportskeeda/sections` | — | Discover Sportskeeda sections and topics |
| `sitemapItems` | `sitemap_items` | `sportskeeda.sitemap_items` | `GET /sportskeeda/sitemap-items` | `slug` (query, optional), `sitemap_url` (query, optional), `offset` (query, optional), `limit` (query, optional) | Page through a Sportskeeda sitemap |
| `sitemaps` | `sitemaps` | `sportskeeda.sitemaps` | `GET /sportskeeda/sitemaps` | — | Discover Sportskeeda sitemap sources |
| `standings` | `standings` | `sportskeeda.standings` | `GET /sportskeeda/standings` | `slug` (query, required), `season` (query, optional; values: `2026`, `2025`, `2024`, `2023`, `2022`, `2021`, `2020`, `2019`, `2018`, `2017`, `2016`, `2015`, `2014`, `2013`) | Get Sportskeeda standings or rankings |
| `standingsOptions` | `standings_options` | `sportskeeda.standings_options` | `GET /sportskeeda/standings-options` | `slug` (query, required), `season` (query, optional; values: `2026`, `2025`, `2024`, `2023`, `2022`, `2021`, `2020`, `2019`, `2018`, `2017`, `2016`, `2015`, `2014`, `2013`) | Discover Sportskeeda college standings seasons and conferences |
| `taxonomySearch` | `taxonomy_search` | `sportskeeda.taxonomy_search` | `GET /sportskeeda/taxonomy-search` | `q` (query, required) | Search Sportskeeda categories and entities |
| `topic` | `topic` | `sportskeeda.topic` | `GET /sportskeeda/topic` | `slug` (query, required) | Get a Sportskeeda topic or entity overview's full content |
| `tradeValues` | `trade_values` | `sportskeeda.trade_values` | `GET /sportskeeda/trade-values` | `slug` (query, required; values: `nfl/fantasy-football-trade-value-charts`, `nfl/dynasty-trade-value-charts`), `position` (query, optional; values: `All`, `QB`, `RB`, `WR`, `TE`), `scoring` (query, optional; values: `ppr`, `non_ppr`, `0.5_ppr`), `superflex` (query, optional), `offset` (query, optional), `limit` (query, optional) | Get NFL redraft or dynasty trade values |
| `transactions` | `transactions` | `sportskeeda.transactions` | `GET /sportskeeda/transactions` | `slug` (query, optional), `season` (query, optional; values: `2020`, `2021`, `2022`, `2023`, `2024`, `2025`, `2026`), `month` (query, required; values: `022020`, `032020`, `042020`, `052020`, `062020`, `072020`, `082020`, `092020`, `102020`, `112020`, `122020`, `012021`, `022021`, `032021`, `042021`, `052021`, `062021`, `072021`, `082021`, `092021`, `102021`, `112021`, `122021`, `012022`, `022022`, `032022`, `042022`, `052022`, `062022`, `072022`, `082022`, `092022`, `102022`, `112022`, `122022`, `012023`, `022023`, `032023`, `042023`, `052023`, `062023`, `072023`, `082023`, `092023`, `102023`, `112023`, `122023`, `012024`, `022024`, `032024`, `042024`, `052024`, `062024`, `072024`, `082024`, `092024`, `102024`, `112024`, `122024`, `012025`, `022025`, `032025`, `042025`, `052025`, `062025`, `072025`, `082025`, `092025`, `102025`, `112025`, `122025`, `012026`, `022026`, `032026`, `042026`, `052026`, `062026`, `072026`, `082026`, `092026`), `page` (query, optional), `per_page` (query, optional) | Get complete monthly NFL league or team transactions |
| `transactionsOptions` | `transactions_options` | `sportskeeda.transactions_options` | `GET /sportskeeda/transactions-options` | `season` (query, optional; values: `2020`, `2021`, `2022`, `2023`, `2024`, `2025`, `2026`) | List NFL transaction seasons, months and team slugs |
| `video` | `video` | `sportskeeda.video` | `GET /sportskeeda/video` | `slug` (query, required) | Get Sportskeeda video metadata |
| `videos` | `videos` | `sportskeeda.videos` | `GET /sportskeeda/videos` | `slug` (query, optional) | List Sportskeeda videos and channels |
| `wikiActivity` | `wiki_activity` | `sportskeeda.wiki_activity` | `GET /sportskeeda/wiki-activity` | `slug` (query, required), `page` (query, optional), `limit` (query, optional), `sort` (query, optional; values: `asc`, `desc`), `sort_by` (query, optional; values: `author_name`, `updated_at`) | List accepted edits for a Sportskeeda Wiki page |
| `wikiArticle` | `wiki_article` | `sportskeeda.wiki_article` | `GET /sportskeeda/wiki-article` | `slug` (query, required) | Get a Sportskeeda Wiki article |
| `wikiCategories` | `wiki_categories` | `sportskeeda.wiki_categories` | `GET /sportskeeda/wiki-categories` | `wiki` (query, required; values: `minecraft`, `terraria`, `naruto`, `tiktok`, `youtube`, `gta`, `one-piece`, `sk-communities`) | List Sportskeeda Wiki categories |
| `wikiContributors` | `wiki_contributors` | `sportskeeda.wiki_contributors` | `GET /sportskeeda/wiki-contributors` | `slug` (query, required), `page` (query, optional), `limit` (query, optional), `sort` (query, optional; values: `asc`, `desc`), `sort_by` (query, optional; values: `author_name`, `contributions`, `updated_at`) | List contributors to a Sportskeeda Wiki page |
| `wikiIssues` | `wiki_issues` | `sportskeeda.wiki_issues` | `GET /sportskeeda/wiki-issues` | `slug` (query, required), `page` (query, optional), `limit` (query, optional), `status` (query, optional; values: `opened`, `closed`) | List reported issues for a Sportskeeda Wiki page |
| `wikiOptions` | `wiki_options` | `sportskeeda.wiki_options` | `GET /sportskeeda/wiki-options` | — | List Sportskeeda Wiki projects |
| `wikiPages` | `wiki_pages` | `sportskeeda.wiki_pages` | `GET /sportskeeda/wiki-pages` | `wiki` (query, required; values: `minecraft`, `terraria`, `naruto`, `tiktok`, `youtube`, `gta`, `one-piece`, `sk-communities`), `page` (query, optional), `limit` (query, optional), `sort` (query, optional; values: `ASC`, `DESC`), `sort_by` (query, optional; values: `last_updated`, `page_size`, `ratings`, `issues_count`), `search` (query, optional) | Search and paginate Sportskeeda Wiki pages |
| `wikiSummary` | `wiki_summary` | `sportskeeda.wiki_summary` | `GET /sportskeeda/wiki-summary` | `slug` (query, required) | Get community counts for a Sportskeeda Wiki page |

## Client forms

- JavaScript: import `SportskeedaClient` (also exported as `Client`) from `@crawlora-org/sportskeeda`; use `new SportskeedaClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SportskeedaClient` (also exported as `Client`) from `crawlora_sportskeeda`; use `with SportskeedaClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSportskeedaClient`, used with `async with` and `await`.
- Rust: add `crawlora-sportskeeda` with Cargo; import `Client` and the generated operation parameter struct, then call `client.sportskeeda.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-sportskeeda/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
