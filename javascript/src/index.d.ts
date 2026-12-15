import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SportskeedaClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  article(params?: OperationParamsMap["sportskeeda-article"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  author(params?: OperationParamsMap["sportskeeda-author"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collegeBasketballSchedule(params: OperationParamsMap["sportskeeda-college-basketball-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collegeBasketballScheduleOptions(params?: OperationParamsMap["sportskeeda-college-basketball-schedule-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cricketCommentary(params: OperationParamsMap["sportskeeda-cricket-commentary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cricketMatch(params: OperationParamsMap["sportskeeda-cricket-match"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  depthChart(params: OperationParamsMap["sportskeeda-depth-chart"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  draftPicks(params: OperationParamsMap["sportskeeda-draft-picks"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  draftPicksOptions(params: OperationParamsMap["sportskeeda-draft-picks-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventCalendar(params?: OperationParamsMap["sportskeeda-event-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventCalendarOptions(params?: OperationParamsMap["sportskeeda-event-calendar-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  feed(params: OperationParamsMap["sportskeeda-feed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  footballData(params: OperationParamsMap["sportskeeda-football-data"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  footballOptions(params?: OperationParamsMap["sportskeeda-football-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guessingGame(params: OperationParamsMap["sportskeeda-guessing-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guessingGameEntities(params: OperationParamsMap["sportskeeda-guessing-game-entities"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guessingGames(params?: OperationParamsMap["sportskeeda-guessing-games"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  nbaQueries(params?: OperationParamsMap["sportskeeda-nba-queries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params?: OperationParamsMap["sportskeeda-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pageData(params: OperationParamsMap["sportskeeda-page-data"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pageOptions(params: OperationParamsMap["sportskeeda-page-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerStats(params: OperationParamsMap["sportskeeda-player-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  profile(params: OperationParamsMap["sportskeeda-profile"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  quiz(params: OperationParamsMap["sportskeeda-quiz"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  quizCategories(params?: OperationParamsMap["sportskeeda-quiz-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  quizzes(params: OperationParamsMap["sportskeeda-quizzes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  salaryCap(params: OperationParamsMap["sportskeeda-salary-cap"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  schedule(params: OperationParamsMap["sportskeeda-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sections(params?: OperationParamsMap["sportskeeda-sections"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemapItems(params?: OperationParamsMap["sportskeeda-sitemap-items"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemaps(params?: OperationParamsMap["sportskeeda-sitemaps"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  standings(params: OperationParamsMap["sportskeeda-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  standingsOptions(params: OperationParamsMap["sportskeeda-standings-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  taxonomySearch(params: OperationParamsMap["sportskeeda-taxonomy-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  topic(params: OperationParamsMap["sportskeeda-topic"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tradeValues(params: OperationParamsMap["sportskeeda-trade-values"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  transactions(params: OperationParamsMap["sportskeeda-transactions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  transactionsOptions(params?: OperationParamsMap["sportskeeda-transactions-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  video(params: OperationParamsMap["sportskeeda-video"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videos(params?: OperationParamsMap["sportskeeda-videos"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wikiActivity(params: OperationParamsMap["sportskeeda-wiki-activity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wikiArticle(params: OperationParamsMap["sportskeeda-wiki-article"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wikiCategories(params: OperationParamsMap["sportskeeda-wiki-categories"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wikiContributors(params: OperationParamsMap["sportskeeda-wiki-contributors"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wikiIssues(params: OperationParamsMap["sportskeeda-wiki-issues"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wikiOptions(params?: OperationParamsMap["sportskeeda-wiki-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wikiPages(params: OperationParamsMap["sportskeeda-wiki-pages"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wikiSummary(params: OperationParamsMap["sportskeeda-wiki-summary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  article(params?: OperationParamsMap["sportskeeda-article"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  author(params?: OperationParamsMap["sportskeeda-author"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collegeBasketballSchedule(params: OperationParamsMap["sportskeeda-college-basketball-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collegeBasketballScheduleOptions(params?: OperationParamsMap["sportskeeda-college-basketball-schedule-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cricketCommentary(params: OperationParamsMap["sportskeeda-cricket-commentary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cricketMatch(params: OperationParamsMap["sportskeeda-cricket-match"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  depthChart(params: OperationParamsMap["sportskeeda-depth-chart"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  draftPicks(params: OperationParamsMap["sportskeeda-draft-picks"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  draftPicksOptions(params: OperationParamsMap["sportskeeda-draft-picks-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventCalendar(params?: OperationParamsMap["sportskeeda-event-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventCalendarOptions(params?: OperationParamsMap["sportskeeda-event-calendar-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  feed(params: OperationParamsMap["sportskeeda-feed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  footballData(params: OperationParamsMap["sportskeeda-football-data"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  footballOptions(params?: OperationParamsMap["sportskeeda-football-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guessingGame(params: OperationParamsMap["sportskeeda-guessing-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guessingGameEntities(params: OperationParamsMap["sportskeeda-guessing-game-entities"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guessingGames(params?: OperationParamsMap["sportskeeda-guessing-games"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  nbaQueries(params?: OperationParamsMap["sportskeeda-nba-queries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params?: OperationParamsMap["sportskeeda-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pageData(params: OperationParamsMap["sportskeeda-page-data"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pageOptions(params: OperationParamsMap["sportskeeda-page-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerStats(params: OperationParamsMap["sportskeeda-player-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  profile(params: OperationParamsMap["sportskeeda-profile"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  quiz(params: OperationParamsMap["sportskeeda-quiz"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  quizCategories(params?: OperationParamsMap["sportskeeda-quiz-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  quizzes(params: OperationParamsMap["sportskeeda-quizzes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  salaryCap(params: OperationParamsMap["sportskeeda-salary-cap"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  schedule(params: OperationParamsMap["sportskeeda-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sections(params?: OperationParamsMap["sportskeeda-sections"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemapItems(params?: OperationParamsMap["sportskeeda-sitemap-items"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemaps(params?: OperationParamsMap["sportskeeda-sitemaps"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  standings(params: OperationParamsMap["sportskeeda-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  standingsOptions(params: OperationParamsMap["sportskeeda-standings-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  taxonomySearch(params: OperationParamsMap["sportskeeda-taxonomy-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  topic(params: OperationParamsMap["sportskeeda-topic"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tradeValues(params: OperationParamsMap["sportskeeda-trade-values"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  transactions(params: OperationParamsMap["sportskeeda-transactions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  transactionsOptions(params?: OperationParamsMap["sportskeeda-transactions-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  video(params: OperationParamsMap["sportskeeda-video"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videos(params?: OperationParamsMap["sportskeeda-videos"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wikiActivity(params: OperationParamsMap["sportskeeda-wiki-activity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wikiArticle(params: OperationParamsMap["sportskeeda-wiki-article"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wikiCategories(params: OperationParamsMap["sportskeeda-wiki-categories"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wikiContributors(params: OperationParamsMap["sportskeeda-wiki-contributors"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wikiIssues(params: OperationParamsMap["sportskeeda-wiki-issues"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wikiOptions(params?: OperationParamsMap["sportskeeda-wiki-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wikiPages(params: OperationParamsMap["sportskeeda-wiki-pages"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wikiSummary(params: OperationParamsMap["sportskeeda-wiki-summary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  article(...args: OperationRequestArgs<"sportskeeda-article">): Promise<OperationResponseMap["sportskeeda-article"]>;
  author(...args: OperationRequestArgs<"sportskeeda-author">): Promise<OperationResponseMap["sportskeeda-author"]>;
  collegeBasketballSchedule(...args: OperationRequestArgs<"sportskeeda-college-basketball-schedule">): Promise<OperationResponseMap["sportskeeda-college-basketball-schedule"]>;
  collegeBasketballScheduleOptions(...args: OperationRequestArgs<"sportskeeda-college-basketball-schedule-options">): Promise<OperationResponseMap["sportskeeda-college-basketball-schedule-options"]>;
  cricketCommentary(...args: OperationRequestArgs<"sportskeeda-cricket-commentary">): Promise<OperationResponseMap["sportskeeda-cricket-commentary"]>;
  cricketMatch(...args: OperationRequestArgs<"sportskeeda-cricket-match">): Promise<OperationResponseMap["sportskeeda-cricket-match"]>;
  depthChart(...args: OperationRequestArgs<"sportskeeda-depth-chart">): Promise<OperationResponseMap["sportskeeda-depth-chart"]>;
  draftPicks(...args: OperationRequestArgs<"sportskeeda-draft-picks">): Promise<OperationResponseMap["sportskeeda-draft-picks"]>;
  draftPicksOptions(...args: OperationRequestArgs<"sportskeeda-draft-picks-options">): Promise<OperationResponseMap["sportskeeda-draft-picks-options"]>;
  eventCalendar(...args: OperationRequestArgs<"sportskeeda-event-calendar">): Promise<OperationResponseMap["sportskeeda-event-calendar"]>;
  eventCalendarOptions(...args: OperationRequestArgs<"sportskeeda-event-calendar-options">): Promise<OperationResponseMap["sportskeeda-event-calendar-options"]>;
  feed(...args: OperationRequestArgs<"sportskeeda-feed">): Promise<OperationResponseMap["sportskeeda-feed"]>;
  footballData(...args: OperationRequestArgs<"sportskeeda-football-data">): Promise<OperationResponseMap["sportskeeda-football-data"]>;
  footballOptions(...args: OperationRequestArgs<"sportskeeda-football-options">): Promise<OperationResponseMap["sportskeeda-football-options"]>;
  guessingGame(...args: OperationRequestArgs<"sportskeeda-guessing-game">): Promise<OperationResponseMap["sportskeeda-guessing-game"]>;
  guessingGameEntities(...args: OperationRequestArgs<"sportskeeda-guessing-game-entities">): Promise<OperationResponseMap["sportskeeda-guessing-game-entities"]>;
  guessingGames(...args: OperationRequestArgs<"sportskeeda-guessing-games">): Promise<OperationResponseMap["sportskeeda-guessing-games"]>;
  nbaQueries(...args: OperationRequestArgs<"sportskeeda-nba-queries">): Promise<OperationResponseMap["sportskeeda-nba-queries"]>;
  news(...args: OperationRequestArgs<"sportskeeda-news">): Promise<OperationResponseMap["sportskeeda-news"]>;
  pageData(...args: OperationRequestArgs<"sportskeeda-page-data">): Promise<OperationResponseMap["sportskeeda-page-data"]>;
  pageOptions(...args: OperationRequestArgs<"sportskeeda-page-options">): Promise<OperationResponseMap["sportskeeda-page-options"]>;
  playerStats(...args: OperationRequestArgs<"sportskeeda-player-stats">): Promise<OperationResponseMap["sportskeeda-player-stats"]>;
  profile(...args: OperationRequestArgs<"sportskeeda-profile">): Promise<OperationResponseMap["sportskeeda-profile"]>;
  quiz(...args: OperationRequestArgs<"sportskeeda-quiz">): Promise<OperationResponseMap["sportskeeda-quiz"]>;
  quizCategories(...args: OperationRequestArgs<"sportskeeda-quiz-categories">): Promise<OperationResponseMap["sportskeeda-quiz-categories"]>;
  quizzes(...args: OperationRequestArgs<"sportskeeda-quizzes">): Promise<OperationResponseMap["sportskeeda-quizzes"]>;
  salaryCap(...args: OperationRequestArgs<"sportskeeda-salary-cap">): Promise<OperationResponseMap["sportskeeda-salary-cap"]>;
  schedule(...args: OperationRequestArgs<"sportskeeda-schedule">): Promise<OperationResponseMap["sportskeeda-schedule"]>;
  sections(...args: OperationRequestArgs<"sportskeeda-sections">): Promise<OperationResponseMap["sportskeeda-sections"]>;
  sitemapItems(...args: OperationRequestArgs<"sportskeeda-sitemap-items">): Promise<OperationResponseMap["sportskeeda-sitemap-items"]>;
  sitemaps(...args: OperationRequestArgs<"sportskeeda-sitemaps">): Promise<OperationResponseMap["sportskeeda-sitemaps"]>;
  standings(...args: OperationRequestArgs<"sportskeeda-standings">): Promise<OperationResponseMap["sportskeeda-standings"]>;
  standingsOptions(...args: OperationRequestArgs<"sportskeeda-standings-options">): Promise<OperationResponseMap["sportskeeda-standings-options"]>;
  taxonomySearch(...args: OperationRequestArgs<"sportskeeda-taxonomy-search">): Promise<OperationResponseMap["sportskeeda-taxonomy-search"]>;
  topic(...args: OperationRequestArgs<"sportskeeda-topic">): Promise<OperationResponseMap["sportskeeda-topic"]>;
  tradeValues(...args: OperationRequestArgs<"sportskeeda-trade-values">): Promise<OperationResponseMap["sportskeeda-trade-values"]>;
  transactions(...args: OperationRequestArgs<"sportskeeda-transactions">): Promise<OperationResponseMap["sportskeeda-transactions"]>;
  transactionsOptions(...args: OperationRequestArgs<"sportskeeda-transactions-options">): Promise<OperationResponseMap["sportskeeda-transactions-options"]>;
  video(...args: OperationRequestArgs<"sportskeeda-video">): Promise<OperationResponseMap["sportskeeda-video"]>;
  videos(...args: OperationRequestArgs<"sportskeeda-videos">): Promise<OperationResponseMap["sportskeeda-videos"]>;
  wikiActivity(...args: OperationRequestArgs<"sportskeeda-wiki-activity">): Promise<OperationResponseMap["sportskeeda-wiki-activity"]>;
  wikiArticle(...args: OperationRequestArgs<"sportskeeda-wiki-article">): Promise<OperationResponseMap["sportskeeda-wiki-article"]>;
  wikiCategories(...args: OperationRequestArgs<"sportskeeda-wiki-categories">): Promise<OperationResponseMap["sportskeeda-wiki-categories"]>;
  wikiContributors(...args: OperationRequestArgs<"sportskeeda-wiki-contributors">): Promise<OperationResponseMap["sportskeeda-wiki-contributors"]>;
  wikiIssues(...args: OperationRequestArgs<"sportskeeda-wiki-issues">): Promise<OperationResponseMap["sportskeeda-wiki-issues"]>;
  wikiOptions(...args: OperationRequestArgs<"sportskeeda-wiki-options">): Promise<OperationResponseMap["sportskeeda-wiki-options"]>;
  wikiPages(...args: OperationRequestArgs<"sportskeeda-wiki-pages">): Promise<OperationResponseMap["sportskeeda-wiki-pages"]>;
  wikiSummary(...args: OperationRequestArgs<"sportskeeda-wiki-summary">): Promise<OperationResponseMap["sportskeeda-wiki-summary"]>;
}
export { SportskeedaClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SportskeedaClient;
