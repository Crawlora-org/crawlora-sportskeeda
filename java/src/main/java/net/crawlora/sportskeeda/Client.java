package net.crawlora.sportskeeda;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Sportskeeda endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 48;
    public static final List<String> OPERATION_IDS = List.of(
            "sportskeeda-article",
            "sportskeeda-author",
            "sportskeeda-college-basketball-schedule",
            "sportskeeda-college-basketball-schedule-options",
            "sportskeeda-cricket-commentary",
            "sportskeeda-cricket-match",
            "sportskeeda-depth-chart",
            "sportskeeda-draft-picks",
            "sportskeeda-draft-picks-options",
            "sportskeeda-event-calendar",
            "sportskeeda-event-calendar-options",
            "sportskeeda-feed",
            "sportskeeda-football-data",
            "sportskeeda-football-options",
            "sportskeeda-guessing-game",
            "sportskeeda-guessing-game-entities",
            "sportskeeda-guessing-games",
            "sportskeeda-nba-queries",
            "sportskeeda-news",
            "sportskeeda-page-data",
            "sportskeeda-page-options",
            "sportskeeda-player-stats",
            "sportskeeda-profile",
            "sportskeeda-quiz",
            "sportskeeda-quiz-categories",
            "sportskeeda-quizzes",
            "sportskeeda-salary-cap",
            "sportskeeda-schedule",
            "sportskeeda-sections",
            "sportskeeda-sitemap-items",
            "sportskeeda-sitemaps",
            "sportskeeda-standings",
            "sportskeeda-standings-options",
            "sportskeeda-taxonomy-search",
            "sportskeeda-topic",
            "sportskeeda-trade-values",
            "sportskeeda-transactions",
            "sportskeeda-transactions-options",
            "sportskeeda-video",
            "sportskeeda-videos",
            "sportskeeda-wiki-activity",
            "sportskeeda-wiki-article",
            "sportskeeda-wiki-categories",
            "sportskeeda-wiki-contributors",
            "sportskeeda-wiki-issues",
            "sportskeeda-wiki-options",
            "sportskeeda-wiki-pages",
            "sportskeeda-wiki-summary"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        addOperations0(operations);
        addOperations1(operations);
        OPERATIONS = Collections.unmodifiableMap(operations);
    }
    private static void addOperations0(Map<String, Operation> operations) {
        operations.put("sportskeeda-article", new Operation("sportskeeda-article", "GET", "/sportskeeda/article", Map.ofEntries(Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-author", new Operation("sportskeeda-author", "GET", "/sportskeeda/author", Map.ofEntries(Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-college-basketball-schedule", new Operation("sportskeeda-college-basketball-schedule", "GET", "/sportskeeda/college-basketball-schedule", Map.ofEntries(Map.entry("date", new Param("date", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-college-basketball-schedule-options", new Operation("sportskeeda-college-basketball-schedule-options", "GET", "/sportskeeda/college-basketball-schedule-options", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-cricket-commentary", new Operation("sportskeeda-cricket-commentary", "GET", "/sportskeeda/cricket-commentary", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "hi", "ta", "te", "bho"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-cricket-match", new Operation("sportskeeda-cricket-match", "GET", "/sportskeeda/cricket-match", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-depth-chart", new Operation("sportskeeda-depth-chart", "GET", "/sportskeeda/depth-chart", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of("nfl/depth-chart"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-draft-picks", new Operation("sportskeeda-draft-picks", "GET", "/sportskeeda/draft-picks", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("round", new Param("round", "query", false, "string", List.of(), "csv")), Map.entry("position", new Param("position", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-draft-picks-options", new Operation("sportskeeda-draft-picks-options", "GET", "/sportskeeda/draft-picks-options", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-event-calendar", new Operation("sportskeeda-event-calendar", "GET", "/sportskeeda/event-calendar", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("us", "india"), "csv")), Map.entry("sport", new Param("sport", "query", false, "string", List.of("NFL", "Football", "MLB", "College Football", "NBA", "College Basketball", "NHL", "WNBA", "Golf", "Tennis", "NASCAR", "WWE", "Boxing", "UFC", "MMA", "Formula 1", "College Baseball", "IndyCar", "AEW", "MotoGP", "Wrestling", "Cricket", "Table Tennis", "Chess", "Kabaddi", "Hockey", "Badminton", "Athletics"), "csv")), Map.entry("month", new Param("month", "query", false, "array", List.of("2026-09", "2026-10", "2026-11", "2026-12"), "multi")), Map.entry("start_date", new Param("start_date", "query", false, "string", List.of(), "csv")), Map.entry("end_date", new Param("end_date", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-event-calendar-options", new Operation("sportskeeda-event-calendar-options", "GET", "/sportskeeda/event-calendar-options", Map.of(), List.of("application/json")));
        operations.put("sportskeeda-feed", new Operation("sportskeeda-feed", "GET", "/sportskeeda/feed", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-football-data", new Operation("sportskeeda-football-data", "GET", "/sportskeeda/football-data", Map.ofEntries(Map.entry("event", new Param("event", "query", true, "string", List.of(), "csv")), Map.entry("matchday", new Param("matchday", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-football-options", new Operation("sportskeeda-football-options", "GET", "/sportskeeda/football-options", Map.ofEntries(Map.entry("event", new Param("event", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-guessing-game", new Operation("sportskeeda-guessing-game", "GET", "/sportskeeda/guessing-game", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of("wwe/brainbuster-wwe-player-guessing-game", "nfl/gridle-nfl-player-guessing-game"), "csv")), Map.entry("date", new Param("date", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-guessing-game-entities", new Operation("sportskeeda-guessing-game-entities", "GET", "/sportskeeda/guessing-game-entities", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of("wwe/brainbuster-wwe-player-guessing-game", "nfl/gridle-nfl-player-guessing-game"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-guessing-games", new Operation("sportskeeda-guessing-games", "GET", "/sportskeeda/guessing-games", Map.of(), List.of("application/json")));
        operations.put("sportskeeda-nba-queries", new Operation("sportskeeda-nba-queries", "GET", "/sportskeeda/nba-queries", Map.ofEntries(Map.entry("category", new Param("category", "query", false, "string", List.of("player-stat", "player-vs-team"), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-news", new Operation("sportskeeda-news", "GET", "/sportskeeda/news", Map.of(), List.of("application/json")));
        operations.put("sportskeeda-page-data", new Operation("sportskeeda-page-data", "GET", "/sportskeeda/page-data", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of(), "csv")), Map.entry("conference", new Param("conference", "query", false, "string", List.of("all-conferences", "all-fbs-i-a", "atlantic-coast", "big-ten", "mid-american", "pac-12", "southeastern", "independents-fbs", "big-12", "conference-usa", "mountain-west", "sun-belt", "aac", "all-fcs-i-aa", "big-sky", "missouri-valley", "ivy-league", "mid-eastern-athletic", "ohio-valley", "patriot-league", "pioneer-league", "southern", "southland", "swac", "northeast", "independents-fcs", "big-south", "caa", "united-athletic"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-page-options", new Operation("sportskeeda-page-options", "GET", "/sportskeeda/page-options", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-player-stats", new Operation("sportskeeda-player-stats", "GET", "/sportskeeda/player-stats", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("event_type", new Param("event_type", "query", false, "string", List.of("0", "1", "2", "3"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-profile", new Operation("sportskeeda-profile", "GET", "/sportskeeda/profile", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-quiz", new Operation("sportskeeda-quiz", "GET", "/sportskeeda/quiz", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-quiz-categories", new Operation("sportskeeda-quiz-categories", "GET", "/sportskeeda/quiz-categories", Map.of(), List.of("application/json")));
        operations.put("sportskeeda-quizzes", new Operation("sportskeeda-quizzes", "GET", "/sportskeeda/quizzes", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of("anime/quiz", "cricket/quiz", "daily-soaps/quiz", "esports/quiz", "fortnite/quiz", "minecraft/quiz", "movies/quiz", "pokemon/quiz", "shows/quiz", "tennis/quiz", "wwe/quiz"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-salary-cap", new Operation("sportskeeda-salary-cap", "GET", "/sportskeeda/salary-cap", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("player", "cap_number", "cut_pre_june_1_dead_money", "cut_pre_june_1_cap_saving", "cut_post_june_1_dead_money", "cut_post_june_1_cap_saving", "trade_pre_june_1_dead_money", "trade_pre_june_1_cap_saving", "trade_post_june_1_dead_money", "trade_post_june_1_cap_saving", "restructure_cap_saving", "extension_cap_saving"), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("asc", "desc"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-schedule", new Operation("sportskeeda-schedule", "GET", "/sportskeeda/schedule", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-sections", new Operation("sportskeeda-sections", "GET", "/sportskeeda/sections", Map.of(), List.of("application/json")));
        operations.put("sportskeeda-sitemap-items", new Operation("sportskeeda-sitemap-items", "GET", "/sportskeeda/sitemap-items", Map.ofEntries(Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("sitemap_url", new Param("sitemap_url", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-sitemaps", new Operation("sportskeeda-sitemaps", "GET", "/sportskeeda/sitemaps", Map.of(), List.of("application/json")));
        operations.put("sportskeeda-standings", new Operation("sportskeeda-standings", "GET", "/sportskeeda/standings", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of("2026", "2025", "2024", "2023", "2022", "2021", "2020", "2019", "2018", "2017", "2016", "2015", "2014", "2013"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-standings-options", new Operation("sportskeeda-standings-options", "GET", "/sportskeeda/standings-options", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of("2026", "2025", "2024", "2023", "2022", "2021", "2020", "2019", "2018", "2017", "2016", "2015", "2014", "2013"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-taxonomy-search", new Operation("sportskeeda-taxonomy-search", "GET", "/sportskeeda/taxonomy-search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-topic", new Operation("sportskeeda-topic", "GET", "/sportskeeda/topic", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-trade-values", new Operation("sportskeeda-trade-values", "GET", "/sportskeeda/trade-values", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of("nfl/fantasy-football-trade-value-charts", "nfl/dynasty-trade-value-charts"), "csv")), Map.entry("position", new Param("position", "query", false, "string", List.of("All", "QB", "RB", "WR", "TE"), "csv")), Map.entry("scoring", new Param("scoring", "query", false, "string", List.of("ppr", "non_ppr", "0.5_ppr"), "csv")), Map.entry("superflex", new Param("superflex", "query", false, "boolean", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-transactions", new Operation("sportskeeda-transactions", "GET", "/sportskeeda/transactions", Map.ofEntries(Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of("2020", "2021", "2022", "2023", "2024", "2025", "2026"), "csv")), Map.entry("month", new Param("month", "query", true, "string", List.of("022020", "032020", "042020", "052020", "062020", "072020", "082020", "092020", "102020", "112020", "122020", "012021", "022021", "032021", "042021", "052021", "062021", "072021", "082021", "092021", "102021", "112021", "122021", "012022", "022022", "032022", "042022", "052022", "062022", "072022", "082022", "092022", "102022", "112022", "122022", "012023", "022023", "032023", "042023", "052023", "062023", "072023", "082023", "092023", "102023", "112023", "122023", "012024", "022024", "032024", "042024", "052024", "062024", "072024", "082024", "092024", "102024", "112024", "122024", "012025", "022025", "032025", "042025", "052025", "062025", "072025", "082025", "092025", "102025", "112025", "122025", "012026", "022026", "032026", "042026", "052026", "062026", "072026", "082026", "092026"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-transactions-options", new Operation("sportskeeda-transactions-options", "GET", "/sportskeeda/transactions-options", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of("2020", "2021", "2022", "2023", "2024", "2025", "2026"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-video", new Operation("sportskeeda-video", "GET", "/sportskeeda/video", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-videos", new Operation("sportskeeda-videos", "GET", "/sportskeeda/videos", Map.ofEntries(Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
    }

    private static void addOperations1(Map<String, Operation> operations) {
        operations.put("sportskeeda-wiki-activity", new Operation("sportskeeda-wiki-activity", "GET", "/sportskeeda/wiki-activity", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("author_name", "updated_at"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-wiki-article", new Operation("sportskeeda-wiki-article", "GET", "/sportskeeda/wiki-article", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-wiki-categories", new Operation("sportskeeda-wiki-categories", "GET", "/sportskeeda/wiki-categories", Map.ofEntries(Map.entry("wiki", new Param("wiki", "query", true, "string", List.of("minecraft", "terraria", "naruto", "tiktok", "youtube", "gta", "one-piece", "sk-communities"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-wiki-contributors", new Operation("sportskeeda-wiki-contributors", "GET", "/sportskeeda/wiki-contributors", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("author_name", "contributions", "updated_at"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-wiki-issues", new Operation("sportskeeda-wiki-issues", "GET", "/sportskeeda/wiki-issues", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("status", new Param("status", "query", false, "string", List.of("opened", "closed"), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-wiki-options", new Operation("sportskeeda-wiki-options", "GET", "/sportskeeda/wiki-options", Map.of(), List.of("application/json")));
        operations.put("sportskeeda-wiki-pages", new Operation("sportskeeda-wiki-pages", "GET", "/sportskeeda/wiki-pages", Map.ofEntries(Map.entry("wiki", new Param("wiki", "query", true, "string", List.of("minecraft", "terraria", "naruto", "tiktok", "youtube", "gta", "one-piece", "sk-communities"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("ASC", "DESC"), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("last_updated", "page_size", "ratings", "issues_count"), "csv")), Map.entry("search", new Param("search", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("sportskeeda-wiki-summary", new Operation("sportskeeda-wiki-summary", "GET", "/sportskeeda/wiki-summary", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
    }


    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Sportskeeda operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object article(Map<String, ?> params) { return request("sportskeeda-article", params); }
    public Object author(Map<String, ?> params) { return request("sportskeeda-author", params); }
    public Object collegeBasketballSchedule(Map<String, ?> params) { return request("sportskeeda-college-basketball-schedule", params); }
    public Object collegeBasketballScheduleOptions(Map<String, ?> params) { return request("sportskeeda-college-basketball-schedule-options", params); }
    public Object cricketCommentary(Map<String, ?> params) { return request("sportskeeda-cricket-commentary", params); }
    public Object cricketMatch(Map<String, ?> params) { return request("sportskeeda-cricket-match", params); }
    public Object depthChart(Map<String, ?> params) { return request("sportskeeda-depth-chart", params); }
    public Object draftPicks(Map<String, ?> params) { return request("sportskeeda-draft-picks", params); }
    public Object draftPicksOptions(Map<String, ?> params) { return request("sportskeeda-draft-picks-options", params); }
    public Object eventCalendar(Map<String, ?> params) { return request("sportskeeda-event-calendar", params); }
    public Object eventCalendarOptions(Map<String, ?> params) { return request("sportskeeda-event-calendar-options", params); }
    public Object feed(Map<String, ?> params) { return request("sportskeeda-feed", params); }
    public Object footballData(Map<String, ?> params) { return request("sportskeeda-football-data", params); }
    public Object footballOptions(Map<String, ?> params) { return request("sportskeeda-football-options", params); }
    public Object guessingGame(Map<String, ?> params) { return request("sportskeeda-guessing-game", params); }
    public Object guessingGameEntities(Map<String, ?> params) { return request("sportskeeda-guessing-game-entities", params); }
    public Object guessingGames(Map<String, ?> params) { return request("sportskeeda-guessing-games", params); }
    public Object nbaQueries(Map<String, ?> params) { return request("sportskeeda-nba-queries", params); }
    public Object news(Map<String, ?> params) { return request("sportskeeda-news", params); }
    public Object pageData(Map<String, ?> params) { return request("sportskeeda-page-data", params); }
    public Object pageOptions(Map<String, ?> params) { return request("sportskeeda-page-options", params); }
    public Object playerStats(Map<String, ?> params) { return request("sportskeeda-player-stats", params); }
    public Object profile(Map<String, ?> params) { return request("sportskeeda-profile", params); }
    public Object quiz(Map<String, ?> params) { return request("sportskeeda-quiz", params); }
    public Object quizCategories(Map<String, ?> params) { return request("sportskeeda-quiz-categories", params); }
    public Object quizzes(Map<String, ?> params) { return request("sportskeeda-quizzes", params); }
    public Object salaryCap(Map<String, ?> params) { return request("sportskeeda-salary-cap", params); }
    public Object schedule(Map<String, ?> params) { return request("sportskeeda-schedule", params); }
    public Object sections(Map<String, ?> params) { return request("sportskeeda-sections", params); }
    public Object sitemapItems(Map<String, ?> params) { return request("sportskeeda-sitemap-items", params); }
    public Object sitemaps(Map<String, ?> params) { return request("sportskeeda-sitemaps", params); }
    public Object standings(Map<String, ?> params) { return request("sportskeeda-standings", params); }
    public Object standingsOptions(Map<String, ?> params) { return request("sportskeeda-standings-options", params); }
    public Object taxonomySearch(Map<String, ?> params) { return request("sportskeeda-taxonomy-search", params); }
    public Object topic(Map<String, ?> params) { return request("sportskeeda-topic", params); }
    public Object tradeValues(Map<String, ?> params) { return request("sportskeeda-trade-values", params); }
    public Object transactions(Map<String, ?> params) { return request("sportskeeda-transactions", params); }
    public Object transactionsOptions(Map<String, ?> params) { return request("sportskeeda-transactions-options", params); }
    public Object video(Map<String, ?> params) { return request("sportskeeda-video", params); }
    public Object videos(Map<String, ?> params) { return request("sportskeeda-videos", params); }
    public Object wikiActivity(Map<String, ?> params) { return request("sportskeeda-wiki-activity", params); }
    public Object wikiArticle(Map<String, ?> params) { return request("sportskeeda-wiki-article", params); }
    public Object wikiCategories(Map<String, ?> params) { return request("sportskeeda-wiki-categories", params); }
    public Object wikiContributors(Map<String, ?> params) { return request("sportskeeda-wiki-contributors", params); }
    public Object wikiIssues(Map<String, ?> params) { return request("sportskeeda-wiki-issues", params); }
    public Object wikiOptions(Map<String, ?> params) { return request("sportskeeda-wiki-options", params); }
    public Object wikiPages(Map<String, ?> params) { return request("sportskeeda-wiki-pages", params); }
    public Object wikiSummary(Map<String, ?> params) { return request("sportskeeda-wiki-summary", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
