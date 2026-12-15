import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SportskeedaClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-sportskeeda-js/0.1.0" });
    this["article"] = (...args) => this.request("sportskeeda-article", ...args);
    this["author"] = (...args) => this.request("sportskeeda-author", ...args);
    this["collegeBasketballSchedule"] = (...args) => this.request("sportskeeda-college-basketball-schedule", ...args);
    this["collegeBasketballScheduleOptions"] = (...args) => this.request("sportskeeda-college-basketball-schedule-options", ...args);
    this["cricketCommentary"] = (...args) => this.request("sportskeeda-cricket-commentary", ...args);
    this["cricketMatch"] = (...args) => this.request("sportskeeda-cricket-match", ...args);
    this["depthChart"] = (...args) => this.request("sportskeeda-depth-chart", ...args);
    this["draftPicks"] = (...args) => this.request("sportskeeda-draft-picks", ...args);
    this["draftPicksOptions"] = (...args) => this.request("sportskeeda-draft-picks-options", ...args);
    this["eventCalendar"] = (...args) => this.request("sportskeeda-event-calendar", ...args);
    this["eventCalendarOptions"] = (...args) => this.request("sportskeeda-event-calendar-options", ...args);
    this["feed"] = (...args) => this.request("sportskeeda-feed", ...args);
    this["footballData"] = (...args) => this.request("sportskeeda-football-data", ...args);
    this["footballOptions"] = (...args) => this.request("sportskeeda-football-options", ...args);
    this["guessingGame"] = (...args) => this.request("sportskeeda-guessing-game", ...args);
    this["guessingGameEntities"] = (...args) => this.request("sportskeeda-guessing-game-entities", ...args);
    this["guessingGames"] = (...args) => this.request("sportskeeda-guessing-games", ...args);
    this["nbaQueries"] = (...args) => this.request("sportskeeda-nba-queries", ...args);
    this["news"] = (...args) => this.request("sportskeeda-news", ...args);
    this["pageData"] = (...args) => this.request("sportskeeda-page-data", ...args);
    this["pageOptions"] = (...args) => this.request("sportskeeda-page-options", ...args);
    this["playerStats"] = (...args) => this.request("sportskeeda-player-stats", ...args);
    this["profile"] = (...args) => this.request("sportskeeda-profile", ...args);
    this["quiz"] = (...args) => this.request("sportskeeda-quiz", ...args);
    this["quizCategories"] = (...args) => this.request("sportskeeda-quiz-categories", ...args);
    this["quizzes"] = (...args) => this.request("sportskeeda-quizzes", ...args);
    this["salaryCap"] = (...args) => this.request("sportskeeda-salary-cap", ...args);
    this["schedule"] = (...args) => this.request("sportskeeda-schedule", ...args);
    this["sections"] = (...args) => this.request("sportskeeda-sections", ...args);
    this["sitemapItems"] = (...args) => this.request("sportskeeda-sitemap-items", ...args);
    this["sitemaps"] = (...args) => this.request("sportskeeda-sitemaps", ...args);
    this["standings"] = (...args) => this.request("sportskeeda-standings", ...args);
    this["standingsOptions"] = (...args) => this.request("sportskeeda-standings-options", ...args);
    this["taxonomySearch"] = (...args) => this.request("sportskeeda-taxonomy-search", ...args);
    this["topic"] = (...args) => this.request("sportskeeda-topic", ...args);
    this["tradeValues"] = (...args) => this.request("sportskeeda-trade-values", ...args);
    this["transactions"] = (...args) => this.request("sportskeeda-transactions", ...args);
    this["transactionsOptions"] = (...args) => this.request("sportskeeda-transactions-options", ...args);
    this["video"] = (...args) => this.request("sportskeeda-video", ...args);
    this["videos"] = (...args) => this.request("sportskeeda-videos", ...args);
    this["wikiActivity"] = (...args) => this.request("sportskeeda-wiki-activity", ...args);
    this["wikiArticle"] = (...args) => this.request("sportskeeda-wiki-article", ...args);
    this["wikiCategories"] = (...args) => this.request("sportskeeda-wiki-categories", ...args);
    this["wikiContributors"] = (...args) => this.request("sportskeeda-wiki-contributors", ...args);
    this["wikiIssues"] = (...args) => this.request("sportskeeda-wiki-issues", ...args);
    this["wikiOptions"] = (...args) => this.request("sportskeeda-wiki-options", ...args);
    this["wikiPages"] = (...args) => this.request("sportskeeda-wiki-pages", ...args);
    this["wikiSummary"] = (...args) => this.request("sportskeeda-wiki-summary", ...args);
  }
}

export { SportskeedaClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SportskeedaClient;
