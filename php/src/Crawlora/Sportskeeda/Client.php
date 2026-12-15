<?php

declare(strict_types=1);

namespace Crawlora\Sportskeeda;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'sportskeeda';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 48;
    public const OPERATION_IDS = ["sportskeeda-article", "sportskeeda-author", "sportskeeda-college-basketball-schedule", "sportskeeda-college-basketball-schedule-options", "sportskeeda-cricket-commentary", "sportskeeda-cricket-match", "sportskeeda-depth-chart", "sportskeeda-draft-picks", "sportskeeda-draft-picks-options", "sportskeeda-event-calendar", "sportskeeda-event-calendar-options", "sportskeeda-feed", "sportskeeda-football-data", "sportskeeda-football-options", "sportskeeda-guessing-game", "sportskeeda-guessing-game-entities", "sportskeeda-guessing-games", "sportskeeda-nba-queries", "sportskeeda-news", "sportskeeda-page-data", "sportskeeda-page-options", "sportskeeda-player-stats", "sportskeeda-profile", "sportskeeda-quiz", "sportskeeda-quiz-categories", "sportskeeda-quizzes", "sportskeeda-salary-cap", "sportskeeda-schedule", "sportskeeda-sections", "sportskeeda-sitemap-items", "sportskeeda-sitemaps", "sportskeeda-standings", "sportskeeda-standings-options", "sportskeeda-taxonomy-search", "sportskeeda-topic", "sportskeeda-trade-values", "sportskeeda-transactions", "sportskeeda-transactions-options", "sportskeeda-video", "sportskeeda-videos", "sportskeeda-wiki-activity", "sportskeeda-wiki-article", "sportskeeda-wiki-categories", "sportskeeda-wiki-contributors", "sportskeeda-wiki-issues", "sportskeeda-wiki-options", "sportskeeda-wiki-pages", "sportskeeda-wiki-summary"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"sportskeeda-article": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-article", "method": "GET", "params": [{"description": "Sportskeeda article path without host; preferred over url", "in": "query", "name": "slug", "type": "string", "x-example": "football/rumor-psg-handed-major-lionel-messi-injury-scare-ahead-bayern-munich-clash-latest-fitness-update-reports"}, {"description": "Canonical Sportskeeda article URL; alternative to slug", "in": "query", "name": "url", "type": "string", "x-example": "https://www.sportskeeda.com/football/rumor-psg-handed-major-lionel-messi-injury-scare-ahead-bayern-munich-clash-latest-fitness-update-reports"}], "path": "/sportskeeda/article", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-author": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-author", "method": "GET", "params": [{"description": "Sportskeeda author slug, e.g. sripad", "in": "query", "name": "slug", "type": "string", "x-example": "sripad"}, {"description": "Canonical Sportskeeda /author/<slug> URL; alternative to slug", "in": "query", "name": "url", "type": "string", "x-example": "https://www.sportskeeda.com/author/sripad"}], "path": "/sportskeeda/author", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-college-basketball-schedule": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-college-basketball-schedule", "method": "GET", "params": [{"description": "Game date in YYYY-MM-DD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "2026-11-02"}, {"description": "Season starting year returned by college-basketball-schedule-options", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/sportskeeda/college-basketball-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "required": true, "type": "string"}, {"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-college-basketball-schedule-options": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-college-basketball-schedule-options", "method": "GET", "params": [{"description": "A season starting year from the live seasons list; defaults to the current schedule season", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/sportskeeda/college-basketball-schedule-options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-cricket-commentary": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-cricket-commentary", "method": "GET", "params": [{"description": "Host-free match path returned by /sportskeeda/schedule", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "live-cricket-score/india-vs-west-indies-2nd-odi-30-september-2026"}, {"description": "Nonzero 24-character lowercase hexadecimal commentary ID from /sportskeeda/cricket-match commentary", "in": "query", "name": "cursor", "type": "string", "x-example": "6abba0970c04cda719d37b18"}, {"description": "Older-comment language; valid only with cursor", "enum": ["en", "hi", "ta", "te", "bho"], "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/sportskeeda/cricket-commentary", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["en", "hi", "ta", "te", "bho"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-cricket-match": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-cricket-match", "method": "GET", "params": [{"description": "Host-free match path returned by /sportskeeda/schedule", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "live-cricket-score/india-vs-west-indies-2nd-odi-30-september-2026"}], "path": "/sportskeeda/cricket-match", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-depth-chart": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-depth-chart", "method": "GET", "params": [{"description": "Must be nfl/depth-chart", "enum": ["nfl/depth-chart"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/depth-chart"}], "path": "/sportskeeda/depth-chart", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl/depth-chart"], "in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-draft-picks": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-draft-picks", "method": "GET", "params": [{"description": "NFL team draft-picks page path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/san-francisco-49ers/draft-picks"}, {"description": "Year from draft-picks-options; omit for all years", "in": "query", "name": "year", "type": "integer", "x-example": 2025}, {"description": "Exact round from draft-picks-options; historical special labels are accepted", "in": "query", "name": "round", "type": "string", "x-example": "1"}, {"description": "Exact position from draft-picks-options", "in": "query", "name": "position", "type": "string", "x-example": "QB"}, {"description": "Case-insensitive player-name substring, at most 100 characters", "in": "query", "name": "q", "type": "string", "x-example": "Purdy"}, {"description": "Page number, 1-1000; default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Records per page, 1-500; default 100", "in": "query", "name": "per_page", "type": "integer", "x-example": 100}], "path": "/sportskeeda/draft-picks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "round", "type": "string"}, {"in": "query", "name": "position", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-draft-picks-options": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-draft-picks-options", "method": "GET", "params": [{"description": "NFL team draft-picks page path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/san-francisco-49ers/draft-picks"}], "path": "/sportskeeda/draft-picks-options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-event-calendar": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-event-calendar", "method": "GET", "params": [{"default": "us", "description": "Calendar region", "enum": ["us", "india"], "in": "query", "name": "region", "type": "string"}, {"description": "Exact sport label offered for the selected region; see event-calendar-options", "enum": ["NFL", "Football", "MLB", "College Football", "NBA", "College Basketball", "NHL", "WNBA", "Golf", "Tennis", "NASCAR", "WWE", "Boxing", "UFC", "MMA", "Formula 1", "College Baseball", "IndyCar", "AEW", "MotoGP", "Wrestling", "Cricket", "Table Tennis", "Chess", "Kabaddi", "Hockey", "Badminton", "Athletics"], "in": "query", "name": "sport", "type": "string"}, {"collectionFormat": "multi", "description": "One or more offered calendar months in YYYY-MM format; repeat this parameter for multiple months", "in": "query", "items": {"enum": ["2026-09", "2026-10", "2026-11", "2026-12"], "type": "string"}, "name": "month", "type": "array"}, {"description": "Inclusive range start in YYYY-MM-DD; provide together with end_date", "in": "query", "name": "start_date", "type": "string", "x-example": "2026-09-01"}, {"description": "Inclusive range end in YYYY-MM-DD; provide together with start_date", "in": "query", "name": "end_date", "type": "string", "x-example": "2026-09-30"}], "path": "/sportskeeda/event-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["us", "india"], "in": "query", "name": "region", "type": "string"}, {"enum": ["NFL", "Football", "MLB", "College Football", "NBA", "College Basketball", "NHL", "WNBA", "Golf", "Tennis", "NASCAR", "WWE", "Boxing", "UFC", "MMA", "Formula 1", "College Baseball", "IndyCar", "AEW", "MotoGP", "Wrestling", "Cricket", "Table Tennis", "Chess", "Kabaddi", "Hockey", "Badminton", "Athletics"], "in": "query", "name": "sport", "type": "string"}, {"collectionFormat": "multi", "enum": ["2026-09", "2026-10", "2026-11", "2026-12"], "in": "query", "name": "month", "type": "array"}, {"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-event-calendar-options": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-event-calendar-options", "method": "GET", "params": [], "path": "/sportskeeda/event-calendar-options", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "sportskeeda-feed": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-feed", "method": "GET", "params": [{"description": "Sportskeeda path without host, such as wwe, go/epl, or player/jannik-sinner/news", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "wwe"}, {"default": 1, "description": "Source page, for feeds with pagination; defaults to 1", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/sportskeeda/feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-football-data": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-football-data", "method": "GET", "params": [{"description": "Tournament slug from football-options; current selector: featured, epl, uefa-champions-league, uefa-nations-league, la-liga, ligue-1, mls, bundesliga", "in": "query", "name": "event", "required": true, "type": "string", "x-example": "epl"}, {"description": "Round slug from football-options for the selected event", "in": "query", "name": "matchday", "type": "string", "x-example": "round-5"}], "path": "/sportskeeda/football-data", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event", "required": true, "type": "string"}, {"in": "query", "name": "matchday", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-football-options": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-football-options", "method": "GET", "params": [{"description": "Live tournament slug; current selector: featured, epl, uefa-champions-league, uefa-nations-league, la-liga, ligue-1, mls, bundesliga. Omit to list tournaments only", "in": "query", "name": "event", "type": "string", "x-example": "epl"}], "path": "/sportskeeda/football-options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-guessing-game": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-guessing-game", "method": "GET", "params": [{"description": "Discovered host-free game page path", "enum": ["wwe/brainbuster-wwe-player-guessing-game", "nfl/gridle-nfl-player-guessing-game"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "wwe/brainbuster-wwe-player-guessing-game"}, {"description": "Puzzle date in YYYY-MM-DD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "2026-09-30"}], "path": "/sportskeeda/guessing-game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["wwe/brainbuster-wwe-player-guessing-game", "nfl/gridle-nfl-player-guessing-game"], "in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "date", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-guessing-game-entities": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-guessing-game-entities", "method": "GET", "params": [{"description": "Discovered host-free game page path", "enum": ["wwe/brainbuster-wwe-player-guessing-game", "nfl/gridle-nfl-player-guessing-game"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "wwe/brainbuster-wwe-player-guessing-game"}], "path": "/sportskeeda/guessing-game-entities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["wwe/brainbuster-wwe-player-guessing-game", "nfl/gridle-nfl-player-guessing-game"], "in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-guessing-games": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-guessing-games", "method": "GET", "params": [], "path": "/sportskeeda/guessing-games", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "sportskeeda-nba-queries": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-nba-queries", "method": "GET", "params": [{"description": "Optional category id", "enum": ["player-stat", "player-vs-team"], "in": "query", "name": "category", "type": "string"}, {"default": 0, "description": "Zero-based result offset", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"default": 100, "description": "Page size; 0 or omitted defaults to 100, maximum is 500", "in": "query", "maximum": 500, "minimum": 0, "name": "limit", "type": "integer"}], "path": "/sportskeeda/nba-queries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["player-stat", "player-vs-team"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-news": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-news", "method": "GET", "params": [], "path": "/sportskeeda/news", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "sportskeeda-page-data": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-page-data", "method": "GET", "params": [{"description": "Sportskeeda path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/team-stat/net-yards-per-game-leaders"}, {"description": "Season year offered by this page's page-options filter", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Season phase offered by this page's page-options filter; leaderboard pages offer pre, regular, post", "in": "query", "name": "type", "type": "string", "x-example": "regular"}, {"description": "College-football schedule conference slug from page-options", "enum": ["all-conferences", "all-fbs-i-a", "atlantic-coast", "big-ten", "mid-american", "pac-12", "southeastern", "independents-fbs", "big-12", "conference-usa", "mountain-west", "sun-belt", "aac", "all-fcs-i-aa", "big-sky", "missouri-valley", "ivy-league", "mid-eastern-athletic", "ohio-valley", "patriot-league", "pioneer-league", "southern", "southland", "swac", "northeast", "independents-fcs", "big-south", "caa", "united-athletic"], "in": "query", "name": "conference", "type": "string", "x-example": "big-ten"}], "path": "/sportskeeda/page-data", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "type", "type": "string"}, {"enum": ["all-conferences", "all-fbs-i-a", "atlantic-coast", "big-ten", "mid-american", "pac-12", "southeastern", "independents-fbs", "big-12", "conference-usa", "mountain-west", "sun-belt", "aac", "all-fcs-i-aa", "big-sky", "missouri-valley", "ivy-league", "mid-eastern-athletic", "ohio-valley", "patriot-league", "pioneer-league", "southern", "southland", "swac", "northeast", "independents-fcs", "big-south", "caa", "united-athletic"], "in": "query", "name": "conference", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-page-options": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-page-options", "method": "GET", "params": [{"description": "Sportskeeda path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl"}], "path": "/sportskeeda/page-options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-player-stats": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-player-stats", "method": "GET", "params": [{"description": "NFL or NBA player stats path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/jacoby-brissett/stats"}, {"description": "Event phase offered by this player's stats-event-type-dropdown; NFL offers 0,1,2,3 and NBA offers 0,1,2", "enum": ["0", "1", "2", "3"], "in": "query", "name": "event_type", "type": "string", "x-example": "1"}], "path": "/sportskeeda/player-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["0", "1", "2", "3"], "in": "query", "name": "event_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-profile": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-profile", "method": "GET", "params": [{"description": "Sportskeeda player or team profile path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "player/jannik-sinner"}], "path": "/sportskeeda/profile", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-quiz": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-quiz", "method": "GET", "params": [{"description": "Sportskeeda quiz path without host, discovered through /sportskeeda/quizzes", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "wwe/quiz/how-well-know-cody-rhodes"}], "path": "/sportskeeda/quiz", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-quiz-categories": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-quiz-categories", "method": "GET", "params": [], "path": "/sportskeeda/quiz-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "sportskeeda-quizzes": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-quizzes", "method": "GET", "params": [{"description": "Sportskeeda quiz category path without host", "enum": ["anime/quiz", "cricket/quiz", "daily-soaps/quiz", "esports/quiz", "fortnite/quiz", "minecraft/quiz", "movies/quiz", "pokemon/quiz", "shows/quiz", "tennis/quiz", "wwe/quiz"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "anime/quiz"}], "path": "/sportskeeda/quizzes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["anime/quiz", "cricket/quiz", "daily-soaps/quiz", "esports/quiz", "fortnite/quiz", "minecraft/quiz", "movies/quiz", "pokemon/quiz", "shows/quiz", "tennis/quiz", "wwe/quiz"], "in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-salary-cap": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-salary-cap", "method": "GET", "params": [{"description": "NFL team salary-cap page path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/san-francisco-49ers/salary-cap"}, {"description": "Case-insensitive player-name substring, at most 100 characters", "in": "query", "name": "q", "type": "string", "x-example": "Purdy"}, {"description": "Sortable column; omit to preserve source order", "enum": ["player", "cap_number", "cut_pre_june_1_dead_money", "cut_pre_june_1_cap_saving", "cut_post_june_1_dead_money", "cut_post_june_1_cap_saving", "trade_pre_june_1_dead_money", "trade_pre_june_1_cap_saving", "trade_post_june_1_dead_money", "trade_post_june_1_cap_saving", "restructure_cap_saving", "extension_cap_saving"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Sort direction; requires sort_by; default asc", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}], "path": "/sportskeeda/salary-cap", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"enum": ["player", "cap_number", "cut_pre_june_1_dead_money", "cut_pre_june_1_cap_saving", "cut_post_june_1_dead_money", "cut_post_june_1_cap_saving", "trade_pre_june_1_dead_money", "trade_pre_june_1_cap_saving", "trade_post_june_1_dead_money", "trade_post_june_1_cap_saving", "restructure_cap_saving", "extension_cap_saving"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-schedule": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-schedule", "method": "GET", "params": [{"description": "Sportskeeda schedule path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/schedule"}], "path": "/sportskeeda/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-sections": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-sections", "method": "GET", "params": [], "path": "/sportskeeda/sections", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "sportskeeda-sitemap-items": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-sitemap-items", "method": "GET", "params": [{"description": "Sitemap slug returned by /sportskeeda/sitemaps; preferred", "in": "query", "name": "slug", "type": "string", "x-example": "tournaments.xml"}, {"description": "Exact sitemap URL; alternative to slug", "in": "query", "name": "sitemap_url", "type": "string", "x-example": "https://www.sportskeeda.com/tournaments.xml"}, {"default": 0, "description": "Zero-based item offset", "in": "query", "maximum": 1000000, "minimum": 0, "name": "offset", "type": "integer"}, {"default": 100, "description": "Page size from 1 to 500; defaults to 100", "in": "query", "maximum": 500, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/sportskeeda/sitemap-items", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "sitemap_url", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-sitemaps", "method": "GET", "params": [], "path": "/sportskeeda/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "sportskeeda-standings": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-standings", "method": "GET", "params": [{"description": "Sportskeeda standings or rankings path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/standings"}, {"description": "College basketball season starting year; live values from standings-options", "enum": [2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013], "in": "query", "name": "season", "type": "integer", "x-example": 2025}], "path": "/sportskeeda/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["2026", "2025", "2024", "2023", "2022", "2021", "2020", "2019", "2018", "2017", "2016", "2015", "2014", "2013"], "in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-standings-options": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-standings-options", "method": "GET", "params": [{"description": "College basketball standings slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "college-basketball/college-basketball-standings"}, {"description": "A live-offered starting year; selects its conference list", "enum": [2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013], "in": "query", "name": "season", "type": "integer", "x-example": 2025}], "path": "/sportskeeda/standings-options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["2026", "2025", "2024", "2023", "2022", "2021", "2020", "2019", "2018", "2017", "2016", "2015", "2014", "2013"], "in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-taxonomy-search": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-taxonomy-search", "method": "GET", "params": [{"description": "Search phrase; punctuation is replaced with spaces and the result is capped at 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "nfl draft"}], "path": "/sportskeeda/taxonomy-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-topic": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-topic", "method": "GET", "params": [{"description": "Canonical Sportskeeda topic, event, team or player path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "football/jurgen-klopp"}], "path": "/sportskeeda/topic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-trade-values": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-trade-values", "method": "GET", "params": [{"description": "Chart path without host", "enum": ["nfl/fantasy-football-trade-value-charts", "nfl/dynasty-trade-value-charts"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nfl/fantasy-football-trade-value-charts"}, {"default": "All", "description": "Displayed position section; defaults to All", "enum": ["All", "QB", "RB", "WR", "TE"], "in": "query", "name": "position", "type": "string"}, {"default": "ppr", "description": "Scoring system; defaults to ppr", "enum": ["ppr", "non_ppr", "0.5_ppr"], "in": "query", "name": "scoring", "type": "string"}, {"default": false, "description": "Use superflex chart; defaults to false", "in": "query", "name": "superflex", "type": "boolean"}, {"default": 0, "description": "Zero-based player offset", "in": "query", "maximum": 1000000, "minimum": 0, "name": "offset", "type": "integer"}, {"default": 100, "description": "Page size from 1 to 500", "in": "query", "maximum": 500, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/sportskeeda/trade-values", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl/fantasy-football-trade-value-charts", "nfl/dynasty-trade-value-charts"], "in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["All", "QB", "RB", "WR", "TE"], "in": "query", "name": "position", "type": "string"}, {"enum": ["ppr", "non_ppr", "0.5_ppr"], "in": "query", "name": "scoring", "type": "string"}, {"in": "query", "name": "superflex", "type": "boolean"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-transactions": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-transactions", "method": "GET", "params": [{"description": "Host-free page slug; nfl/transactions or an NFL team transactions slug", "in": "query", "name": "slug", "type": "string", "x-example": "nfl/dallas-cowboys/transactions"}, {"description": "Season start year; current live choices: 2020,2021,2022,2023,2024,2025,2026; defaults to current", "enum": [2020, 2021, 2022, 2023, 2024, 2025, 2026], "in": "query", "name": "season", "type": "integer"}, {"description": "MMYYYY month code from transactions-options for the selected season; current live union is listed here", "enum": ["022020", "032020", "042020", "052020", "062020", "072020", "082020", "092020", "102020", "112020", "122020", "012021", "022021", "032021", "042021", "052021", "062021", "072021", "082021", "092021", "102021", "112021", "122021", "012022", "022022", "032022", "042022", "052022", "062022", "072022", "082022", "092022", "102022", "112022", "122022", "012023", "022023", "032023", "042023", "052023", "062023", "072023", "082023", "092023", "102023", "112023", "122023", "012024", "022024", "032024", "042024", "052024", "062024", "072024", "082024", "092024", "102024", "112024", "122024", "012025", "022025", "032025", "042025", "052025", "062025", "072025", "082025", "092025", "102025", "112025", "122025", "012026", "022026", "032026", "042026", "052026", "062026", "072026", "082026", "092026"], "in": "query", "name": "month", "required": true, "type": "string", "x-example": "092026"}, {"description": "Page number, 1-1000; default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Records per page, 1-500; default 100", "in": "query", "name": "per_page", "type": "integer", "x-example": 100}], "path": "/sportskeeda/transactions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "type": "string"}, {"enum": ["2020", "2021", "2022", "2023", "2024", "2025", "2026"], "in": "query", "name": "season", "type": "integer"}, {"enum": ["022020", "032020", "042020", "052020", "062020", "072020", "082020", "092020", "102020", "112020", "122020", "012021", "022021", "032021", "042021", "052021", "062021", "072021", "082021", "092021", "102021", "112021", "122021", "012022", "022022", "032022", "042022", "052022", "062022", "072022", "082022", "092022", "102022", "112022", "122022", "012023", "022023", "032023", "042023", "052023", "062023", "072023", "082023", "092023", "102023", "112023", "122023", "012024", "022024", "032024", "042024", "052024", "062024", "072024", "082024", "092024", "102024", "112024", "122024", "012025", "022025", "032025", "042025", "052025", "062025", "072025", "082025", "092025", "102025", "112025", "122025", "012026", "022026", "032026", "042026", "052026", "062026", "072026", "082026", "092026"], "in": "query", "name": "month", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-transactions-options": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-transactions-options", "method": "GET", "params": [{"description": "Season start year; current live choices: 2020,2021,2022,2023,2024,2025,2026; defaults to current", "enum": [2020, 2021, 2022, 2023, 2024, 2025, 2026], "in": "query", "name": "season", "type": "integer"}], "path": "/sportskeeda/transactions-options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["2020", "2021", "2022", "2023", "2024", "2025", "2026"], "in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "sportskeeda-video": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-video", "method": "GET", "params": [{"description": "Individual Sportskeeda video page path without host", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "cricket/sunil-naraine-batting-cpl"}], "path": "/sportskeeda/video", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-videos": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-videos", "method": "GET", "params": [{"default": "videos", "description": "Video listing path without host; defaults to videos", "in": "query", "name": "slug", "type": "string", "x-example": "go/epl/videos"}], "path": "/sportskeeda/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-wiki-activity": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-wiki-activity", "method": "GET", "params": [{"description": "Host-free Wiki page path_slug from sportskeeda-wiki-pages", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "minecraft-wiki/achievements"}, {"default": 1, "description": "1-based page", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"default": 50, "description": "Activity items per page", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}, {"default": "desc", "description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"default": "updated_at", "description": "Activity sort field", "enum": ["author_name", "updated_at"], "in": "query", "name": "sort_by", "type": "string"}], "path": "/sportskeeda/wiki-activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["author_name", "updated_at"], "in": "query", "name": "sort_by", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-wiki-article": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-wiki-article", "method": "GET", "params": [{"description": "Host-free Wiki page path_slug from sportskeeda-wiki-pages", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "minecraft-wiki/achievements"}], "path": "/sportskeeda/wiki-article", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-wiki-categories": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-wiki-categories", "method": "GET", "params": [{"description": "Project slug returned by sportskeeda-wiki-options", "enum": ["minecraft", "terraria", "naruto", "tiktok", "youtube", "gta", "one-piece", "sk-communities"], "in": "query", "name": "wiki", "required": true, "type": "string", "x-example": "minecraft"}], "path": "/sportskeeda/wiki-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["minecraft", "terraria", "naruto", "tiktok", "youtube", "gta", "one-piece", "sk-communities"], "in": "query", "name": "wiki", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-wiki-contributors": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-wiki-contributors", "method": "GET", "params": [{"description": "Host-free Wiki page path_slug from sportskeeda-wiki-pages", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "minecraft-wiki/achievements"}, {"default": 1, "description": "1-based page", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"default": 50, "description": "Contributors per page", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}, {"default": "desc", "description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"default": "contributions", "description": "Contributor sort field", "enum": ["author_name", "contributions", "updated_at"], "in": "query", "name": "sort_by", "type": "string"}], "path": "/sportskeeda/wiki-contributors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["author_name", "contributions", "updated_at"], "in": "query", "name": "sort_by", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-wiki-issues": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-wiki-issues", "method": "GET", "params": [{"description": "Host-free Wiki page path_slug from sportskeeda-wiki-pages", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "minecraft-wiki/achievements"}, {"default": 1, "description": "1-based page", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"default": 10, "description": "Issues per page", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}, {"default": "opened", "description": "Issue status", "enum": ["opened", "closed"], "in": "query", "name": "status", "type": "string"}], "path": "/sportskeeda/wiki-issues", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["opened", "closed"], "in": "query", "name": "status", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-wiki-options": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-wiki-options", "method": "GET", "params": [], "path": "/sportskeeda/wiki-options", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "sportskeeda-wiki-pages": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-wiki-pages", "method": "GET", "params": [{"description": "Project slug returned by sportskeeda-wiki-options", "enum": ["minecraft", "terraria", "naruto", "tiktok", "youtube", "gta", "one-piece", "sk-communities"], "in": "query", "name": "wiki", "required": true, "type": "string", "x-example": "minecraft"}, {"default": 1, "description": "1-based catalog page", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"default": 10, "description": "Items per page", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string"}, {"default": "last_updated", "description": "Catalog field to sort by", "enum": ["last_updated", "page_size", "ratings", "issues_count"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Title or page search text; sent upstream as searchText", "in": "query", "maxLength": 100, "name": "search", "type": "string"}], "path": "/sportskeeda/wiki-pages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["minecraft", "terraria", "naruto", "tiktok", "youtube", "gta", "one-piece", "sk-communities"], "in": "query", "name": "wiki", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["last_updated", "page_size", "ratings", "issues_count"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "search", "type": "string"}], "security": ["ApiKeyAuth"]}, "sportskeeda-wiki-summary": {"bodyParam": null, "bodyRequired": false, "id": "sportskeeda-wiki-summary", "method": "GET", "params": [{"description": "Host-free Wiki page path_slug from sportskeeda-wiki-pages", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "minecraft-wiki/achievements"}], "path": "/sportskeeda/wiki-summary", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-sportskeeda-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function article(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-article", $params, $responseType);
    }
    public function author(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-author", $params, $responseType);
    }
    public function college_basketball_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-college-basketball-schedule", $params, $responseType);
    }
    public function college_basketball_schedule_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-college-basketball-schedule-options", $params, $responseType);
    }
    public function cricket_commentary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-cricket-commentary", $params, $responseType);
    }
    public function cricket_match(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-cricket-match", $params, $responseType);
    }
    public function depth_chart(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-depth-chart", $params, $responseType);
    }
    public function draft_picks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-draft-picks", $params, $responseType);
    }
    public function draft_picks_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-draft-picks-options", $params, $responseType);
    }
    public function event_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-event-calendar", $params, $responseType);
    }
    public function event_calendar_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-event-calendar-options", $params, $responseType);
    }
    public function feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-feed", $params, $responseType);
    }
    public function football_data(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-football-data", $params, $responseType);
    }
    public function football_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-football-options", $params, $responseType);
    }
    public function guessing_game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-guessing-game", $params, $responseType);
    }
    public function guessing_game_entities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-guessing-game-entities", $params, $responseType);
    }
    public function guessing_games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-guessing-games", $params, $responseType);
    }
    public function nba_queries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-nba-queries", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-news", $params, $responseType);
    }
    public function page_data(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-page-data", $params, $responseType);
    }
    public function page_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-page-options", $params, $responseType);
    }
    public function player_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-player-stats", $params, $responseType);
    }
    public function profile(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-profile", $params, $responseType);
    }
    public function quiz(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-quiz", $params, $responseType);
    }
    public function quiz_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-quiz-categories", $params, $responseType);
    }
    public function quizzes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-quizzes", $params, $responseType);
    }
    public function salary_cap(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-salary-cap", $params, $responseType);
    }
    public function schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-schedule", $params, $responseType);
    }
    public function sections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-sections", $params, $responseType);
    }
    public function sitemap_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-sitemap-items", $params, $responseType);
    }
    public function sitemaps(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-sitemaps", $params, $responseType);
    }
    public function standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-standings", $params, $responseType);
    }
    public function standings_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-standings-options", $params, $responseType);
    }
    public function taxonomy_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-taxonomy-search", $params, $responseType);
    }
    public function topic(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-topic", $params, $responseType);
    }
    public function trade_values(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-trade-values", $params, $responseType);
    }
    public function transactions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-transactions", $params, $responseType);
    }
    public function transactions_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-transactions-options", $params, $responseType);
    }
    public function video(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-video", $params, $responseType);
    }
    public function videos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-videos", $params, $responseType);
    }
    public function wiki_activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-wiki-activity", $params, $responseType);
    }
    public function wiki_article(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-wiki-article", $params, $responseType);
    }
    public function wiki_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-wiki-categories", $params, $responseType);
    }
    public function wiki_contributors(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-wiki-contributors", $params, $responseType);
    }
    public function wiki_issues(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-wiki-issues", $params, $responseType);
    }
    public function wiki_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-wiki-options", $params, $responseType);
    }
    public function wiki_pages(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-wiki-pages", $params, $responseType);
    }
    public function wiki_summary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("sportskeeda-wiki-summary", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
