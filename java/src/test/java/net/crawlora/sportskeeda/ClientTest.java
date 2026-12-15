package net.crawlora.sportskeeda;

import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class ClientTest {
    private HttpServer server;
    private volatile int status = 200;
    private volatile String contentType = "application/json";
    private volatile String body = "{\"ok\":true}";
    private volatile long delayMillis;
    private final AtomicReference<String> seenKey = new AtomicReference<>();
    private final AtomicReference<String> seenUri = new AtomicReference<>();
    private String baseUrl;

    @BeforeEach void startServer() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            seenKey.set(exchange.getRequestHeaders().getFirst("x-api-key"));
            seenUri.set(exchange.getRequestURI().toASCIIString());
            try { if (delayMillis > 0) Thread.sleep(delayMillis); }
            catch (InterruptedException error) { Thread.currentThread().interrupt(); }
            byte[] bytes = body.getBytes(java.nio.charset.StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", contentType);
            exchange.sendResponseHeaders(status, bytes.length);
            try (var output = exchange.getResponseBody()) { output.write(bytes); }
        });
        server.start();
        baseUrl = "http://127.0.0.1:" + server.getAddress().getPort() + "/api/v1";
    }

    @AfterEach void stopServer() { if (server != null) server.stop(0); }

    @Test void platformCatalogIsAnExactAllowlistAndExposesDirectMethod() throws Exception {
        assertEquals(48, Client.OPERATION_IDS.size());
        assertEquals(List.of("sportskeeda-article", "sportskeeda-author", "sportskeeda-college-basketball-schedule", "sportskeeda-college-basketball-schedule-options", "sportskeeda-cricket-commentary", "sportskeeda-cricket-match", "sportskeeda-depth-chart", "sportskeeda-draft-picks", "sportskeeda-draft-picks-options", "sportskeeda-event-calendar", "sportskeeda-event-calendar-options", "sportskeeda-feed", "sportskeeda-football-data", "sportskeeda-football-options", "sportskeeda-guessing-game", "sportskeeda-guessing-game-entities", "sportskeeda-guessing-games", "sportskeeda-nba-queries", "sportskeeda-news", "sportskeeda-page-data", "sportskeeda-page-options", "sportskeeda-player-stats", "sportskeeda-profile", "sportskeeda-quiz", "sportskeeda-quiz-categories", "sportskeeda-quizzes", "sportskeeda-salary-cap", "sportskeeda-schedule", "sportskeeda-sections", "sportskeeda-sitemap-items", "sportskeeda-sitemaps", "sportskeeda-standings", "sportskeeda-standings-options", "sportskeeda-taxonomy-search", "sportskeeda-topic", "sportskeeda-trade-values", "sportskeeda-transactions", "sportskeeda-transactions-options", "sportskeeda-video", "sportskeeda-videos", "sportskeeda-wiki-activity", "sportskeeda-wiki-article", "sportskeeda-wiki-categories", "sportskeeda-wiki-contributors", "sportskeeda-wiki-issues", "sportskeeda-wiki-options", "sportskeeda-wiki-pages", "sportskeeda-wiki-summary"), Client.OPERATION_IDS);
        assertEquals(new java.util.TreeSet<>(Client.OPERATION_IDS), new java.util.TreeSet<>(Client.operations().keySet()));
        assertEquals(Client.OPERATION_IDS.size(), new Client("key").getOperationCount());
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertThrows(IllegalArgumentException.class, () -> client.request("instagram-search", Map.of()));
            Object result = client.request("sportskeeda-article", Map.ofEntries(Map.entry("slug", "value &/one")));
            assertInstanceOf(Map.class, result);
            assertEquals("test-key", seenKey.get());
            assertTrue(seenUri.get().startsWith("/api/v1/"));
            assertTrue(seenUri.get().contains("%26"), "query values should be URL encoded");
            // This operation has no path parameters to encode.
        }
    }

    @Test void directMethodUsesTheSameOperationDispatch() throws Exception {
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            Object result = Client.class.getMethod("article", Map.class).invoke(client, Map.ofEntries(Map.entry("slug", "value &/one")));
            assertInstanceOf(Map.class, result);
        }
    }

    @Test void returnsPlainTextWhenTheHostedResponseIsText() {
        contentType = "text/plain; charset=utf-8";
        body = "line one\nline two";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertEquals("line one\nline two", client.request("sportskeeda-article", Map.of()));
        }
    }

    @Test void surfacesHttpErrorsAndTimeouts() {
        status = 422;
        body = "{\"code\":422,\"msg\":\"bad input\"}";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            CrawloraException error = assertThrows(CrawloraException.class,
                    () -> client.request("sportskeeda-article", Map.ofEntries(Map.entry("slug", "value &/one"))));
            assertEquals(422, error.statusCode());
            assertTrue(error.getMessage().contains("bad input"));
        }
        status = 200;
        delayMillis = 250;
        try (Client client = new Client("test-key", baseUrl, Duration.ofMillis(20))) {
            assertThrows(CrawloraException.class, () -> client.request("sportskeeda-article", Map.ofEntries(Map.entry("slug", "value &/one"))));
        }
    }

    @Test void rejectsInvalidEnumsAndClosedClientCalls() {
        assertThrows(IllegalArgumentException.class, () -> new Client("key", baseUrl, Duration.ofSeconds(1)).request("sportskeeda-cricket-commentary", Map.ofEntries(Map.entry("slug", "sample"), Map.entry("language", "__invalid_java_test_enum__"))));
        Client client = new Client("key", baseUrl, Duration.ofSeconds(1));
        client.close();
        assertThrows(IllegalStateException.class, () -> client.request("sportskeeda-article", Map.ofEntries(Map.entry("slug", "value &/one"))));
    }
}
