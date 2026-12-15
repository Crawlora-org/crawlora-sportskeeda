"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class SportskeedaClient(CrawloraClient):
    """Synchronous Sportskeeda API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-sportskeeda-python/0.1.0')
        super().__init__(*args, **kwargs)

    def article(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-article', params, response_type=response_type, timeout=timeout, headers=headers)

    def author(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-author', params, response_type=response_type, timeout=timeout, headers=headers)

    def college_basketball_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-college-basketball-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def college_basketball_schedule_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-college-basketball-schedule-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def cricket_commentary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-cricket-commentary', params, response_type=response_type, timeout=timeout, headers=headers)

    def cricket_match(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-cricket-match', params, response_type=response_type, timeout=timeout, headers=headers)

    def depth_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-depth-chart', params, response_type=response_type, timeout=timeout, headers=headers)

    def draft_picks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-draft-picks', params, response_type=response_type, timeout=timeout, headers=headers)

    def draft_picks_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-draft-picks-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def event_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-event-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def event_calendar_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-event-calendar-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def football_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-football-data', params, response_type=response_type, timeout=timeout, headers=headers)

    def football_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-football-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def guessing_game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-guessing-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def guessing_game_entities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-guessing-game-entities', params, response_type=response_type, timeout=timeout, headers=headers)

    def guessing_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-guessing-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def nba_queries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-nba-queries', params, response_type=response_type, timeout=timeout, headers=headers)

    def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def page_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-page-data', params, response_type=response_type, timeout=timeout, headers=headers)

    def page_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-page-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-player-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-profile', params, response_type=response_type, timeout=timeout, headers=headers)

    def quiz(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-quiz', params, response_type=response_type, timeout=timeout, headers=headers)

    def quiz_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-quiz-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def quizzes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-quizzes', params, response_type=response_type, timeout=timeout, headers=headers)

    def salary_cap(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-salary-cap', params, response_type=response_type, timeout=timeout, headers=headers)

    def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def sections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-sections', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemap_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-sitemap-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-sitemaps', params, response_type=response_type, timeout=timeout, headers=headers)

    def standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def standings_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-standings-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def taxonomy_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-taxonomy-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def topic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-topic', params, response_type=response_type, timeout=timeout, headers=headers)

    def trade_values(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-trade-values', params, response_type=response_type, timeout=timeout, headers=headers)

    def transactions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-transactions', params, response_type=response_type, timeout=timeout, headers=headers)

    def transactions_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-transactions-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def video(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-video', params, response_type=response_type, timeout=timeout, headers=headers)

    def videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    def wiki_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-wiki-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def wiki_article(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-wiki-article', params, response_type=response_type, timeout=timeout, headers=headers)

    def wiki_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-wiki-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def wiki_contributors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-wiki-contributors', params, response_type=response_type, timeout=timeout, headers=headers)

    def wiki_issues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-wiki-issues', params, response_type=response_type, timeout=timeout, headers=headers)

    def wiki_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-wiki-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def wiki_pages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-wiki-pages', params, response_type=response_type, timeout=timeout, headers=headers)

    def wiki_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sportskeeda-wiki-summary', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncSportskeedaClient(AsyncCrawloraClient):
    """Asynchronous Sportskeeda API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-sportskeeda-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def article(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-article', params, response_type=response_type, timeout=timeout, headers=headers)

    async def author(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-author', params, response_type=response_type, timeout=timeout, headers=headers)

    async def college_basketball_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-college-basketball-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def college_basketball_schedule_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-college-basketball-schedule-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cricket_commentary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-cricket-commentary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cricket_match(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-cricket-match', params, response_type=response_type, timeout=timeout, headers=headers)

    async def depth_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-depth-chart', params, response_type=response_type, timeout=timeout, headers=headers)

    async def draft_picks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-draft-picks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def draft_picks_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-draft-picks-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-event-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event_calendar_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-event-calendar-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def football_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-football-data', params, response_type=response_type, timeout=timeout, headers=headers)

    async def football_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-football-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guessing_game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-guessing-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guessing_game_entities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-guessing-game-entities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guessing_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-guessing-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def nba_queries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-nba-queries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def page_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-page-data', params, response_type=response_type, timeout=timeout, headers=headers)

    async def page_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-page-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-player-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-profile', params, response_type=response_type, timeout=timeout, headers=headers)

    async def quiz(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-quiz', params, response_type=response_type, timeout=timeout, headers=headers)

    async def quiz_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-quiz-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def quizzes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-quizzes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def salary_cap(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-salary-cap', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-sections', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemap_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-sitemap-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-sitemaps', params, response_type=response_type, timeout=timeout, headers=headers)

    async def standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def standings_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-standings-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def taxonomy_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-taxonomy-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def topic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-topic', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trade_values(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-trade-values', params, response_type=response_type, timeout=timeout, headers=headers)

    async def transactions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-transactions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def transactions_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-transactions-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-video', params, response_type=response_type, timeout=timeout, headers=headers)

    async def videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wiki_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-wiki-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wiki_article(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-wiki-article', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wiki_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-wiki-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wiki_contributors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-wiki-contributors', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wiki_issues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-wiki-issues', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wiki_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-wiki-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wiki_pages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-wiki-pages', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wiki_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sportskeeda-wiki-summary', params, response_type=response_type, timeout=timeout, headers=headers)
