from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPublicnewsSportskeedaWikiSummaryResponseDoc = TypedDict('ModelPublicnewsSportskeedaWikiSummaryResponseDoc', {
    'data': NotRequired[ModelSportskeedaWikiSummaryResponse],
}, total=False)

ModelSportskeedaWikiSummaryResponse = TypedDict('ModelSportskeedaWikiSummaryResponse', {
    'open_issues_count': NotRequired[int],
    'slug': NotRequired[str],
    'total_activity_count': NotRequired[int],
    'total_contributor_count': NotRequired[int],
    'wiki': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaWikiPagesResponseDoc = TypedDict('ModelPublicnewsSportskeedaWikiPagesResponseDoc', {
    'data': NotRequired[ModelSportskeedaWikiPagesResponse],
}, total=False)

ModelSportskeedaWikiPagesResponse = TypedDict('ModelSportskeedaWikiPagesResponse', {
    'items': NotRequired[list[ModelSportskeedaWikiPageItem]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'search': NotRequired[str],
    'sort': NotRequired[str],
    'sort_by': NotRequired[str],
    'total_items': NotRequired[int],
    'wiki': NotRequired[str],
}, total=False)

ModelSportskeedaWikiPageItem = TypedDict('ModelSportskeedaWikiPageItem', {
    'id': NotRequired[str],
    'image': NotRequired[str],
    'meta': NotRequired[ModelSportskeedaWikiPageMeta],
    'path_slug': NotRequired[str],
    'post_count': NotRequired[int],
    'slug': NotRequired[str],
    'taxonomy': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSportskeedaWikiPageMeta = TypedDict('ModelSportskeedaWikiPageMeta', {
    'issues_count': NotRequired[int],
    'last_updated': NotRequired[str],
    'page_size': NotRequired[int],
    'ratings': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaWikiOptionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaWikiOptionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaWikiOptionsResponse],
}, total=False)

ModelSportskeedaWikiOptionsResponse = TypedDict('ModelSportskeedaWikiOptionsResponse', {
    'wikis': NotRequired[list[ModelSportskeedaWikiOption]],
}, total=False)

ModelSportskeedaWikiOption = TypedDict('ModelSportskeedaWikiOption', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'taxonomy_id': NotRequired[str],
    'taxonomy_slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaWikiIssuesResponseDoc = TypedDict('ModelPublicnewsSportskeedaWikiIssuesResponseDoc', {
    'data': NotRequired[ModelSportskeedaWikiIssuesResponse],
}, total=False)

ModelSportskeedaWikiIssuesResponse = TypedDict('ModelSportskeedaWikiIssuesResponse', {
    'closed_issues_count': NotRequired[int],
    'issues': NotRequired[list[ModelSportskeedaWikiIssue]],
    'limit': NotRequired[int],
    'opened_issues_count': NotRequired[int],
    'page': NotRequired[int],
    'slug': NotRequired[str],
    'status': NotRequired[str],
    'total_pages': NotRequired[int],
    'wiki': NotRequired[str],
}, total=False)

ModelSportskeedaWikiIssue = TypedDict('ModelSportskeedaWikiIssue', {
    'created_at': NotRequired[str],
    'creator_ip': NotRequired[str],
    'creator_name': NotRequired[str],
    'creator_slug': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[int],
    'last_opened_at': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaWikiContributorsResponseDoc = TypedDict('ModelPublicnewsSportskeedaWikiContributorsResponseDoc', {
    'data': NotRequired[ModelSportskeedaWikiContributorsResponse],
}, total=False)

ModelSportskeedaWikiContributorsResponse = TypedDict('ModelSportskeedaWikiContributorsResponse', {
    'contributors': NotRequired[list[ModelSportskeedaWikiContribution]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'slug': NotRequired[str],
    'sort': NotRequired[str],
    'sort_by': NotRequired[str],
    'total_items': NotRequired[int],
    'total_pages': NotRequired[int],
    'wiki': NotRequired[str],
}, total=False)

ModelSportskeedaWikiContribution = TypedDict('ModelSportskeedaWikiContribution', {
    'author_name': NotRequired[str],
    'author_slug': NotRequired[str],
    'bytes_added': NotRequired[str],
    'bytes_removed': NotRequired[str],
    'created_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'parent_wiki_name': NotRequired[str],
    'parent_wiki_slug': NotRequired[str],
    'path_slug': NotRequired[str],
    'status': NotRequired[str],
    'taxonomy_name': NotRequired[str],
    'updated_at': NotRequired[str],
    'version_number': NotRequired[int],
    'words_added': NotRequired[str],
    'words_removed': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaWikiCategoriesResponseDoc = TypedDict('ModelPublicnewsSportskeedaWikiCategoriesResponseDoc', {
    'data': NotRequired[ModelSportskeedaWikiCategoriesResponse],
}, total=False)

ModelSportskeedaWikiCategoriesResponse = TypedDict('ModelSportskeedaWikiCategoriesResponse', {
    'categories': NotRequired[list[ModelSportskeedaWikiCategory]],
    'wiki': NotRequired[str],
}, total=False)

ModelSportskeedaWikiCategory = TypedDict('ModelSportskeedaWikiCategory', {
    'children': NotRequired[list[ModelSportskeedaWikiCategory]],
    'path_slug': NotRequired[str],
    'sequence': NotRequired[int],
    'slug': NotRequired[str],
    'taxonomy_id': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaWikiArticleResponseDoc = TypedDict('ModelPublicnewsSportskeedaWikiArticleResponseDoc', {
    'data': NotRequired[ModelSportskeedaWikiArticleResponse],
}, total=False)

ModelSportskeedaWikiArticleResponse = TypedDict('ModelSportskeedaWikiArticleResponse', {
    'authors': NotRequired[list[str]],
    'description': NotRequired[str],
    'image_url': NotRequired[str],
    'paragraphs': NotRequired[list[str]],
    'published_at': NotRequired[str],
    'section': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'wiki': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaWikiActivityResponseDoc = TypedDict('ModelPublicnewsSportskeedaWikiActivityResponseDoc', {
    'data': NotRequired[ModelSportskeedaWikiActivityResponse],
}, total=False)

ModelSportskeedaWikiActivityResponse = TypedDict('ModelSportskeedaWikiActivityResponse', {
    'activities': NotRequired[list[ModelSportskeedaWikiContribution]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'slug': NotRequired[str],
    'sort': NotRequired[str],
    'sort_by': NotRequired[str],
    'total_items': NotRequired[int],
    'total_pages': NotRequired[int],
    'wiki': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaVideosResponseDoc = TypedDict('ModelPublicnewsSportskeedaVideosResponseDoc', {
    'data': NotRequired[ModelSportskeedaVideosResponse],
}, total=False)

ModelSportskeedaVideosResponse = TypedDict('ModelSportskeedaVideosResponse', {
    'channels': NotRequired[list[ModelSportskeedaPageView]],
    'items': NotRequired[list[ModelSportskeedaVideoItem]],
    'slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSportskeedaVideoItem = TypedDict('ModelSportskeedaVideoItem', {
    'channel': NotRequired[str],
    'duration': NotRequired[str],
    'image': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSportskeedaPageView = TypedDict('ModelSportskeedaPageView', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaVideoResponseDoc = TypedDict('ModelPublicnewsSportskeedaVideoResponseDoc', {
    'data': NotRequired[ModelSportskeedaVideoResponse],
}, total=False)

ModelSportskeedaVideoResponse = TypedDict('ModelSportskeedaVideoResponse', {
    'description': NotRequired[str],
    'id': NotRequired[str],
    'poster': NotRequired[str],
    'slug': NotRequired[str],
    'stream_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaTransactionsOptionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaTransactionsOptionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaTransactionsOptionsResponse],
}, total=False)

ModelSportskeedaTransactionsOptionsResponse = TypedDict('ModelSportskeedaTransactionsOptionsResponse', {
    'months': NotRequired[list[ModelSportskeedaTransactionMonth]],
    'season': NotRequired[int],
    'seasons': NotRequired[list[int]],
    'teams': NotRequired[list[ModelSportskeedaTransactionTeam]],
}, total=False)

ModelSportskeedaTransactionTeam = TypedDict('ModelSportskeedaTransactionTeam', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelSportskeedaTransactionMonth = TypedDict('ModelSportskeedaTransactionMonth', {
    'code': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaTransactionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaTransactionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaTransactionsResponse],
}, total=False)

ModelSportskeedaTransactionsResponse = TypedDict('ModelSportskeedaTransactionsResponse', {
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelSportskeedaTransaction]],
    'month': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'season': NotRequired[int],
    'slug': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSportskeedaTransaction = TypedDict('ModelSportskeedaTransaction', {
    'date': NotRequired[str],
    'description': NotRequired[str],
    'from_team': NotRequired[ModelSportskeedaTransactionParty],
    'id': NotRequired[int],
    'player': NotRequired[ModelSportskeedaTransactionPerson],
    'positions': NotRequired[list[ModelSportskeedaTransactionPosition]],
    'team': NotRequired[ModelSportskeedaTransactionParty],
    'type': NotRequired[str],
}, total=False)

ModelSportskeedaTransactionParty = TypedDict('ModelSportskeedaTransactionParty', {
    'abbr': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelSportskeedaTransactionPosition = TypedDict('ModelSportskeedaTransactionPosition', {
    'abbr': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSportskeedaTransactionPerson = TypedDict('ModelSportskeedaTransactionPerson', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaTradeValuesResponseDoc = TypedDict('ModelPublicnewsSportskeedaTradeValuesResponseDoc', {
    'data': NotRequired[ModelSportskeedaTradeValuesResponse],
}, total=False)

ModelSportskeedaTradeValuesResponse = TypedDict('ModelSportskeedaTradeValuesResponse', {
    'limit': NotRequired[int],
    'mode': NotRequired[str],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'players': NotRequired[list[ModelSportskeedaTradeValuePlayer]],
    'position': NotRequired[str],
    'scoring': NotRequired[str],
    'slug': NotRequired[str],
    'superflex': NotRequired[bool],
    'total': NotRequired[int],
    'updated_at': NotRequired[str],
}, total=False)

ModelSportskeedaTradeValuePlayer = TypedDict('ModelSportskeedaTradeValuePlayer', {
    'name': NotRequired[str],
    'position': NotRequired[str],
    'rank': NotRequired[int],
    'slug': NotRequired[str],
    'team': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaTopicResponseDoc = TypedDict('ModelPublicnewsSportskeedaTopicResponseDoc', {
    'data': NotRequired[ModelSportskeedaTopicResponse],
}, total=False)

ModelSportskeedaTopicResponse = TypedDict('ModelSportskeedaTopicResponse', {
    'author': NotRequired[str],
    'author_slug': NotRequired[str],
    'blocks': NotRequired[list[ModelSportskeedaTopicBlock]],
    'last_modified': NotRequired[str],
    'related': NotRequired[list[ModelSportskeedaFeedItem]],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSportskeedaFeedItem = TypedDict('ModelSportskeedaFeedItem', {
    'age': NotRequired[str],
    'category': NotRequired[str],
    'image': NotRequired[str],
    'section': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSportskeedaTopicBlock = TypedDict('ModelSportskeedaTopicBlock', {
    'alt': NotRequired[str],
    'caption': NotRequired[str],
    'embed_url': NotRequired[str],
    'image': NotRequired[str],
    'items': NotRequired[list[ModelSportskeedaTopicListItem]],
    'level': NotRequired[int],
    'links': NotRequired[list[ModelSportskeedaTopicLink]],
    'ordered': NotRequired[bool],
    'rows': NotRequired[list[list[ModelSportskeedaTopicTableCell]]],
    'text': NotRequired[str],
    'type': NotRequired[Literal['paragraph', 'heading', 'list', 'table', 'image', 'embed']],
}, total=False)

ModelSportskeedaTopicTableCell = TypedDict('ModelSportskeedaTopicTableCell', {
    'colspan': NotRequired[int],
    'header': NotRequired[bool],
    'links': NotRequired[list[ModelSportskeedaTopicLink]],
    'rowspan': NotRequired[int],
    'text': NotRequired[str],
}, total=False)

ModelSportskeedaTopicLink = TypedDict('ModelSportskeedaTopicLink', {
    'slug': NotRequired[str],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSportskeedaTopicListItem = TypedDict('ModelSportskeedaTopicListItem', {
    'links': NotRequired[list[ModelSportskeedaTopicLink]],
    'text': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaTaxonomySearchResponseDoc = TypedDict('ModelPublicnewsSportskeedaTaxonomySearchResponseDoc', {
    'data': NotRequired[ModelSportskeedaTaxonomySearchResponse],
}, total=False)

ModelSportskeedaTaxonomySearchResponse = TypedDict('ModelSportskeedaTaxonomySearchResponse', {
    'query': NotRequired[str],
    'results': NotRequired[list[ModelSportskeedaTaxonomyResult]],
    'taxonomies': NotRequired[list[Literal['category', 'event', 'team', 'player', 'wiki', 'wiki_tag']]],
}, total=False)

ModelSportskeedaTaxonomyResult = TypedDict('ModelSportskeedaTaxonomyResult', {
    'id': NotRequired[str],
    'image': NotRequired[str],
    'path_slug': NotRequired[str],
    'post_count': NotRequired[int],
    'slug': NotRequired[str],
    'taxonomy': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaStandingsOptionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaStandingsOptionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaStandingsOptionsResponse],
}, total=False)

ModelSportskeedaStandingsOptionsResponse = TypedDict('ModelSportskeedaStandingsOptionsResponse', {
    'conferences': NotRequired[list[ModelSportskeedaPageView]],
    'seasons': NotRequired[list[int]],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaTablesResponseDoc = TypedDict('ModelPublicnewsSportskeedaTablesResponseDoc', {
    'data': NotRequired[ModelSportskeedaTablesResponse],
}, total=False)

ModelSportskeedaTablesResponse = TypedDict('ModelSportskeedaTablesResponse', {
    'matches': NotRequired[list[ModelSportskeedaScheduleMatch]],
    'slug': NotRequired[str],
    'status': NotRequired[str],
    'tables': NotRequired[list[ModelSportskeedaDataTable]],
    'title': NotRequired[str],
    'views': NotRequired[list[ModelSportskeedaPageView]],
}, total=False)

ModelSportskeedaDataTable = TypedDict('ModelSportskeedaDataTable', {
    'columns': NotRequired[list[str]],
    'name': NotRequired[str],
    'rows': NotRequired[list[list[ModelSportskeedaTableCell]]],
}, total=False)

ModelSportskeedaTableCell = TypedDict('ModelSportskeedaTableCell', {
    'slug': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelSportskeedaScheduleMatch = TypedDict('ModelSportskeedaScheduleMatch', {
    'competition': NotRequired[str],
    'date_time': NotRequired[str],
    'result': NotRequired[str],
    'score_1': NotRequired[str],
    'score_2': NotRequired[str],
    'slug': NotRequired[str],
    'status': NotRequired[str],
    'team_1': NotRequired[str],
    'team_2': NotRequired[str],
    'venue': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaSitemapsResponseDoc = TypedDict('ModelPublicnewsSportskeedaSitemapsResponseDoc', {
    'data': NotRequired[ModelSportskeedaSitemapsResponse],
}, total=False)

ModelSportskeedaSitemapsResponse = TypedDict('ModelSportskeedaSitemapsResponse', {
    'sources': NotRequired[list[ModelSportskeedaSitemapSource]],
}, total=False)

ModelSportskeedaSitemapSource = TypedDict('ModelSportskeedaSitemapSource', {
    'last_modified': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaSitemapItemsResponseDoc = TypedDict('ModelPublicnewsSportskeedaSitemapItemsResponseDoc', {
    'data': NotRequired[ModelSportskeedaSitemapItemsResponse],
}, total=False)

ModelSportskeedaSitemapItemsResponse = TypedDict('ModelSportskeedaSitemapItemsResponse', {
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelSportskeedaSitemapItem]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'sitemap_url': NotRequired[str],
    'slug': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSportskeedaSitemapItem = TypedDict('ModelSportskeedaSitemapItem', {
    'last_modified': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaSectionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaSectionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaSectionsResponse],
}, total=False)

ModelSportskeedaSectionsResponse = TypedDict('ModelSportskeedaSectionsResponse', {
    'navigation': NotRequired[list[ModelSportskeedaNavigationGroup]],
    'sections': NotRequired[list[ModelSportskeedaSportSection]],
}, total=False)

ModelSportskeedaSportSection = TypedDict('ModelSportskeedaSportSection', {
    'last_modified': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSportskeedaNavigationGroup = TypedDict('ModelSportskeedaNavigationGroup', {
    'items': NotRequired[list[ModelSportskeedaSectionLink]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSportskeedaSectionLink = TypedDict('ModelSportskeedaSectionLink', {
    'external': NotRequired[bool],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaSalaryCapResponseDoc = TypedDict('ModelPublicnewsSportskeedaSalaryCapResponseDoc', {
    'data': NotRequired[ModelSportskeedaSalaryCapResponse],
}, total=False)

ModelSportskeedaSalaryCapResponse = TypedDict('ModelSportskeedaSalaryCapResponse', {
    'active_cap_spend': NotRequired[int],
    'cap_space': NotRequired[int],
    'dead_money': NotRequired[int],
    'order': NotRequired[str],
    'players': NotRequired[list[ModelSportskeedaSalaryCapPlayer]],
    'q': NotRequired[str],
    'salary_cap': NotRequired[int],
    'season': NotRequired[int],
    'slug': NotRequired[str],
    'sort_by': NotRequired[str],
    'status': NotRequired[Literal['ok', 'no_data']],
    'team': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSportskeedaSalaryCapPlayer = TypedDict('ModelSportskeedaSalaryCapPlayer', {
    'breakdown': NotRequired[ModelSportskeedaSalaryBreakdown],
    'cap_number': NotRequired[int],
    'cut_post_june_1_cap_saving': NotRequired[int],
    'cut_post_june_1_dead_money': NotRequired[int],
    'cut_pre_june_1_cap_saving': NotRequired[int],
    'cut_pre_june_1_dead_money': NotRequired[int],
    'extension_cap_saving': NotRequired[int],
    'name': NotRequired[str],
    'restructure_cap_saving': NotRequired[int],
    'slug': NotRequired[str],
    'trade_post_june_1_cap_saving': NotRequired[int],
    'trade_post_june_1_dead_money': NotRequired[int],
    'trade_pre_june_1_cap_saving': NotRequired[int],
    'trade_pre_june_1_dead_money': NotRequired[int],
}, total=False)

ModelSportskeedaSalaryBreakdown = TypedDict('ModelSportskeedaSalaryBreakdown', {
    'base_salary': NotRequired[int],
    'guaranteed': NotRequired[int],
    'option_bonus': NotRequired[int],
    'other_bonus': NotRequired[int],
    'per_game_bonus': NotRequired[int],
    'roster_bonus': NotRequired[int],
    'signing_bonus': NotRequired[int],
    'workout_bonus': NotRequired[int],
}, total=False)

ModelPublicnewsSportskeedaQuizzesResponseDoc = TypedDict('ModelPublicnewsSportskeedaQuizzesResponseDoc', {
    'data': NotRequired[ModelSportskeedaQuizzesResponse],
}, total=False)

ModelSportskeedaQuizzesResponse = TypedDict('ModelSportskeedaQuizzesResponse', {
    'items': NotRequired[list[ModelSportskeedaQuizSummary]],
    'slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSportskeedaQuizSummary = TypedDict('ModelSportskeedaQuizSummary', {
    'image': NotRequired[str],
    'slug': NotRequired[str],
    'time_limit': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaQuizCategoriesResponseDoc = TypedDict('ModelPublicnewsSportskeedaQuizCategoriesResponseDoc', {
    'data': NotRequired[ModelSportskeedaQuizCategoriesResponse],
}, total=False)

ModelSportskeedaQuizCategoriesResponse = TypedDict('ModelSportskeedaQuizCategoriesResponse', {
    'categories': NotRequired[list[ModelSportskeedaQuizCategory]],
}, total=False)

ModelSportskeedaQuizCategory = TypedDict('ModelSportskeedaQuizCategory', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaQuizResponseDoc = TypedDict('ModelPublicnewsSportskeedaQuizResponseDoc', {
    'data': NotRequired[ModelSportskeedaQuizResponse],
}, total=False)

ModelSportskeedaQuizResponse = TypedDict('ModelSportskeedaQuizResponse', {
    'category': NotRequired[str],
    'questions': NotRequired[list[ModelSportskeedaQuizQuestion]],
    'slug': NotRequired[str],
    'time_limit_seconds': NotRequired[int],
    'title': NotRequired[str],
    'version_id': NotRequired[str],
}, total=False)

ModelSportskeedaQuizQuestion = TypedDict('ModelSportskeedaQuizQuestion', {
    'image': NotRequired[str],
    'number': NotRequired[int],
    'options': NotRequired[list[ModelSportskeedaQuizChoice]],
    'text': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSportskeedaQuizChoice = TypedDict('ModelSportskeedaQuizChoice', {
    'text': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaProfileResponseDoc = TypedDict('ModelPublicnewsSportskeedaProfileResponseDoc', {
    'data': NotRequired[ModelSportskeedaProfileResponse],
}, total=False)

ModelSportskeedaProfileResponse = TypedDict('ModelSportskeedaProfileResponse', {
    'description': NotRequired[str],
    'facts': NotRequired[list[ModelSportskeedaProfileFact]],
    'kind': NotRequired[str],
    'name': NotRequired[str],
    'news': NotRequired[list[ModelSportskeedaFeedItem]],
    'slug': NotRequired[str],
}, total=False)

ModelSportskeedaProfileFact = TypedDict('ModelSportskeedaProfileFact', {
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaPlayerStatsResponseDoc = TypedDict('ModelPublicnewsSportskeedaPlayerStatsResponseDoc', {
    'data': NotRequired[ModelSportskeedaPlayerStatsResponse],
}, total=False)

ModelSportskeedaPlayerStatsResponse = TypedDict('ModelSportskeedaPlayerStatsResponse', {
    'event_types': NotRequired[list[ModelSportskeedaPageFilterValue]],
    'records': NotRequired[list[ModelSportskeedaPlayerSeasonStats]],
    'selected_event_type': NotRequired[str],
    'slug': NotRequired[str],
    'sport': NotRequired[str],
    'stat_fields': NotRequired[list[str]],
    'title': NotRequired[str],
}, total=False)

ModelSportskeedaPlayerSeasonStats = TypedDict('ModelSportskeedaPlayerSeasonStats', {
    'event_type': NotRequired[str],
    'games_played': NotRequired[int],
    'games_started': NotRequired[int],
    'metrics': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'season': NotRequired[int],
    'team': NotRequired[ModelSportskeedaPlayerStatsTeam],
}, total=False)

ModelSportskeedaPlayerStatsTeam = TypedDict('ModelSportskeedaPlayerStatsTeam', {
    'abbreviation': NotRequired[str],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelSportskeedaPageFilterValue = TypedDict('ModelSportskeedaPageFilterValue', {
    'name': NotRequired[str],
    'selected': NotRequired[bool],
    'slug': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaPageOptionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaPageOptionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaPageOptionsResponse],
}, total=False)

ModelSportskeedaPageOptionsResponse = TypedDict('ModelSportskeedaPageOptionsResponse', {
    'filters': NotRequired[list[ModelSportskeedaPageFilter]],
    'menus': NotRequired[list[ModelSportskeedaPageMenu]],
    'slug': NotRequired[str],
    'sports': NotRequired[list[ModelSportskeedaPageView]],
    'tabs': NotRequired[list[ModelSportskeedaPageView]],
    'title': NotRequired[str],
    'views': NotRequired[list[ModelSportskeedaPageView]],
}, total=False)

ModelSportskeedaPageMenu = TypedDict('ModelSportskeedaPageMenu', {
    'groups': NotRequired[list[ModelSportskeedaPageGroup]],
    'name': NotRequired[str],
}, total=False)

ModelSportskeedaPageGroup = TypedDict('ModelSportskeedaPageGroup', {
    'items': NotRequired[list[ModelSportskeedaPageView]],
    'name': NotRequired[str],
}, total=False)

ModelSportskeedaPageFilter = TypedDict('ModelSportskeedaPageFilter', {
    'label': NotRequired[str],
    'name': NotRequired[str],
    'values': NotRequired[list[ModelSportskeedaPageFilterValue]],
}, total=False)

ModelPublicnewsNewsResponseDoc = TypedDict('ModelPublicnewsNewsResponseDoc', {
    'data': NotRequired[ModelNewsplatformNewsResponse],
}, total=False)

ModelNewsplatformNewsResponse = TypedDict('ModelNewsplatformNewsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelNewsplatformHeadlineItem]],
}, total=False)

ModelNewsplatformHeadlineItem = TypedDict('ModelNewsplatformHeadlineItem', {
    'author': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'published_at': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaNbaqueriesResponseDoc = TypedDict('ModelPublicnewsSportskeedaNbaqueriesResponseDoc', {
    'data': NotRequired[ModelSportskeedaNbaqueriesResponse],
}, total=False)

ModelSportskeedaNbaqueriesResponse = TypedDict('ModelSportskeedaNbaqueriesResponse', {
    'categories': NotRequired[list[ModelSportskeedaNbaqueryCategory]],
    'category': NotRequired[Literal['player-stat', 'player-vs-team']],
    'items': NotRequired[list[ModelSportskeedaNbaqueryItem]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelSportskeedaNbaqueryItem = TypedDict('ModelSportskeedaNbaqueryItem', {
    'category': NotRequired[Literal['player-stat', 'player-vs-team']],
    'slug': NotRequired[str],
    'subject': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSportskeedaNbaqueryCategory = TypedDict('ModelSportskeedaNbaqueryCategory', {
    'count': NotRequired[int],
    'id': NotRequired[Literal['player-stat', 'player-vs-team']],
    'name': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaGuessingGamesResponseDoc = TypedDict('ModelPublicnewsSportskeedaGuessingGamesResponseDoc', {
    'data': NotRequired[ModelSportskeedaGuessingGamesResponse],
}, total=False)

ModelSportskeedaGuessingGamesResponse = TypedDict('ModelSportskeedaGuessingGamesResponse', {
    'games': NotRequired[list[ModelSportskeedaGuessingGameOption]],
}, total=False)

ModelSportskeedaGuessingGameOption = TypedDict('ModelSportskeedaGuessingGameOption', {
    'game_slug': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaGuessingGameEntitiesResponseDoc = TypedDict('ModelPublicnewsSportskeedaGuessingGameEntitiesResponseDoc', {
    'data': NotRequired[ModelSportskeedaGuessingGameEntitiesResponse],
}, total=False)

ModelSportskeedaGuessingGameEntitiesResponse = TypedDict('ModelSportskeedaGuessingGameEntitiesResponse', {
    'entities': NotRequired[list[ModelSportskeedaGuessingGameEntity]],
    'game_slug': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelSportskeedaGuessingGameEntity = TypedDict('ModelSportskeedaGuessingGameEntity', {
    'age_at_death': NotRequired[int],
    'alias1': NotRequired[str],
    'brand': NotRequired[str],
    'conference': NotRequired[str],
    'date_of_birth': NotRequired[str],
    'dead': NotRequired[str],
    'division': NotRequired[str],
    'experience': NotRequired[str],
    'gender': NotRequired[str],
    'hall_of_fame': NotRequired[str],
    'height_in_inches': NotRequired[int],
    'id': NotRequired[str],
    'identifier': NotRequired[str],
    'name': NotRequired[str],
    'position': NotRequired[str],
    'team': NotRequired[str],
    'touchdowns': NotRequired[int],
    'uniform': NotRequired[int],
    'wrestlemania_appearances': NotRequired[int],
}, total=False)

ModelPublicnewsSportskeedaGuessingGameResponseDoc = TypedDict('ModelPublicnewsSportskeedaGuessingGameResponseDoc', {
    'data': NotRequired[ModelSportskeedaGuessingGameDataResponse],
}, total=False)

ModelSportskeedaGuessingGameDataResponse = TypedDict('ModelSportskeedaGuessingGameDataResponse', {
    'date': NotRequired[str],
    'game_name': NotRequired[str],
    'game_slug': NotRequired[str],
    'instances': NotRequired[list[ModelSportskeedaGuessingGameInstance]],
    'slug': NotRequired[str],
}, total=False)

ModelSportskeedaGuessingGameInstance = TypedDict('ModelSportskeedaGuessingGameInstance', {
    'clues': NotRequired[list[ModelSportskeedaGuessingGameClue]],
    'date': NotRequired[str],
    'id': NotRequired[str],
    'original_image': NotRequired[str],
}, total=False)

ModelSportskeedaGuessingGameClue = TypedDict('ModelSportskeedaGuessingGameClue', {
    'image': NotRequired[str],
    'order': NotRequired[int],
    'text': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaFootballOptionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaFootballOptionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaFootballOptionsResponse],
}, total=False)

ModelSportskeedaFootballOptionsResponse = TypedDict('ModelSportskeedaFootballOptionsResponse', {
    'event': NotRequired[str],
    'events': NotRequired[list[ModelSportskeedaFootballEvent]],
    'matchdays': NotRequired[list[ModelSportskeedaFootballMatchday]],
}, total=False)

ModelSportskeedaFootballMatchday = TypedDict('ModelSportskeedaFootballMatchday', {
    'end': NotRequired[str],
    'match_count': NotRequired[int],
    'name': NotRequired[str],
    'selected': NotRequired[bool],
    'slug': NotRequired[str],
    'start': NotRequired[str],
}, total=False)

ModelSportskeedaFootballEvent = TypedDict('ModelSportskeedaFootballEvent', {
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaFootballDataResponseDoc = TypedDict('ModelPublicnewsSportskeedaFootballDataResponseDoc', {
    'data': NotRequired[ModelSportskeedaFootballDataResponse],
}, total=False)

ModelSportskeedaFootballDataResponse = TypedDict('ModelSportskeedaFootballDataResponse', {
    'event': NotRequired[str],
    'event_name': NotRequired[str],
    'matchday': NotRequired[str],
    'matchday_name': NotRequired[str],
    'matches': NotRequired[list[ModelSportskeedaFootballFixture]],
    'next_matchday': NotRequired[str],
    'previous_matchday': NotRequired[str],
    'standings': NotRequired[list[ModelSportskeedaFootballStanding]],
    'status': NotRequired[Literal['ok', 'no_matches']],
}, total=False)

ModelSportskeedaFootballStanding = TypedDict('ModelSportskeedaFootballStanding', {
    'draws': NotRequired[int],
    'goal_difference': NotRequired[str],
    'goals_against': NotRequired[str],
    'goals_for': NotRequired[str],
    'group': NotRequired[str],
    'league': NotRequired[str],
    'losses': NotRequired[int],
    'played': NotRequired[int],
    'points': NotRequired[int],
    'position': NotRequired[int],
    'qualification': NotRequired[str],
    'team': NotRequired[str],
    'team_code': NotRequired[str],
    'team_slug': NotRequired[str],
    'wins': NotRequired[int],
}, total=False)

ModelSportskeedaFootballFixture = TypedDict('ModelSportskeedaFootballFixture', {
    'away': NotRequired[str],
    'away_score': NotRequired[str],
    'away_slug': NotRequired[str],
    'datetime': NotRequired[str],
    'home': NotRequired[str],
    'home_score': NotRequired[str],
    'home_slug': NotRequired[str],
    'id': NotRequired[str],
    'postponed': NotRequired[bool],
    'result': NotRequired[str],
    'slug': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaFeedResponseDoc = TypedDict('ModelPublicnewsSportskeedaFeedResponseDoc', {
    'data': NotRequired[ModelSportskeedaFeedResponse],
}, total=False)

ModelSportskeedaFeedResponse = TypedDict('ModelSportskeedaFeedResponse', {
    'items': NotRequired[list[ModelSportskeedaFeedItem]],
    'next_page': NotRequired[int],
    'page': NotRequired[int],
    'slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaEventCalendarOptionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaEventCalendarOptionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaEventCalendarOptionsResponse],
}, total=False)

ModelSportskeedaEventCalendarOptionsResponse = TypedDict('ModelSportskeedaEventCalendarOptionsResponse', {
    'regions': NotRequired[list[ModelSportskeedaEventCalendarRegionOptions]],
}, total=False)

ModelSportskeedaEventCalendarRegionOptions = TypedDict('ModelSportskeedaEventCalendarRegionOptions', {
    'months': NotRequired[list[str]],
    'region': NotRequired[Literal['us', 'india']],
    'sports': NotRequired[list[str]],
}, total=False)

ModelPublicnewsSportskeedaEventCalendarResponseDoc = TypedDict('ModelPublicnewsSportskeedaEventCalendarResponseDoc', {
    'data': NotRequired[ModelSportskeedaEventCalendarResponse],
}, total=False)

ModelSportskeedaEventCalendarResponse = TypedDict('ModelSportskeedaEventCalendarResponse', {
    'end_date': NotRequired[str],
    'events': NotRequired[list[ModelSportskeedaCalendarEvent]],
    'months': NotRequired[list[str]],
    'region': NotRequired[Literal['us', 'india']],
    'sport': NotRequired[str],
    'start_date': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSportskeedaCalendarEvent = TypedDict('ModelSportskeedaCalendarEvent', {
    'branding_logo': NotRequired[str],
    'branding_text': NotRequired[str],
    'branding_text_color': NotRequired[str],
    'card_background': NotRequired[str],
    'card_background_color': NotRequired[str],
    'description': NotRequired[str],
    'duration_days': NotRequired[int],
    'end_date': NotRequired[str],
    'image_links': NotRequired[str],
    'invert_text_color': NotRequired[str],
    'month': NotRequired[str],
    'month_label': NotRequired[str],
    'name': NotRequired[str],
    'open_link': NotRequired[str],
    'sport': NotRequired[str],
    'start_date': NotRequired[str],
    'venue': NotRequired[str],
    'videos': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaDraftPicksOptionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaDraftPicksOptionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaDraftPicksOptionsResponse],
}, total=False)

ModelSportskeedaDraftPicksOptionsResponse = TypedDict('ModelSportskeedaDraftPicksOptionsResponse', {
    'positions': NotRequired[list[str]],
    'rounds': NotRequired[list[str]],
    'slug': NotRequired[str],
    'team': NotRequired[str],
    'total': NotRequired[int],
    'years': NotRequired[list[int]],
}, total=False)

ModelPublicnewsSportskeedaDraftPicksResponseDoc = TypedDict('ModelPublicnewsSportskeedaDraftPicksResponseDoc', {
    'data': NotRequired[ModelSportskeedaDraftPicksResponse],
}, total=False)

ModelSportskeedaDraftPicksResponse = TypedDict('ModelSportskeedaDraftPicksResponse', {
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'picks': NotRequired[list[ModelSportskeedaDraftPick]],
    'position': NotRequired[str],
    'q': NotRequired[str],
    'round': NotRequired[str],
    'slug': NotRequired[str],
    'team': NotRequired[str],
    'total': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelSportskeedaDraftPick = TypedDict('ModelSportskeedaDraftPick', {
    'college': NotRequired[str],
    'name': NotRequired[str],
    'overall_pick': NotRequired[str],
    'position': NotRequired[str],
    'round': NotRequired[str],
    'round_pick': NotRequired[str],
    'team_code': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelPublicnewsSportskeedaDepthChartResponseDoc = TypedDict('ModelPublicnewsSportskeedaDepthChartResponseDoc', {
    'data': NotRequired[ModelSportskeedaDepthChartResponse],
}, total=False)

ModelSportskeedaDepthChartResponse = TypedDict('ModelSportskeedaDepthChartResponse', {
    'slug': NotRequired[str],
    'teams': NotRequired[list[ModelSportskeedaDepthChartTeam]],
    'title': NotRequired[str],
}, total=False)

ModelSportskeedaDepthChartTeam = TypedDict('ModelSportskeedaDepthChartTeam', {
    'name': NotRequired[str],
    'positions': NotRequired[list[ModelSportskeedaDepthChartPosition]],
    'slug': NotRequired[str],
}, total=False)

ModelSportskeedaDepthChartPosition = TypedDict('ModelSportskeedaDepthChartPosition', {
    'name': NotRequired[str],
    'players': NotRequired[list[ModelSportskeedaPageView]],
}, total=False)

ModelPublicnewsSportskeedaCricketMatchResponseDoc = TypedDict('ModelPublicnewsSportskeedaCricketMatchResponseDoc', {
    'data': NotRequired[ModelSportskeedaCricketMatchResponse],
}, total=False)

ModelSportskeedaCricketMatchResponse = TypedDict('ModelSportskeedaCricketMatchResponse', {
    'commentary': NotRequired[list[dict[str, Any]]],
    'competition_id': NotRequired[Any],
    'datetime': NotRequired[int],
    'day': NotRequired[str],
    'game_format': NotRequired[int],
    'game_type': NotRequired[str],
    'in_play': NotRequired[bool],
    'info': NotRequired[str],
    'innings': NotRequired[list[dict[str, Any]]],
    'match_id': NotRequired[str],
    'match_number': NotRequired[Any],
    'match_number_with_format': NotRequired[str],
    'match_status': NotRequired[str],
    'now_batting': NotRequired[dict[str, Any]],
    'now_bowling': NotRequired[dict[str, Any]],
    'score_strip': NotRequired[list[dict[str, Any]]],
    'series': NotRequired[str],
    'series_keeda_slug': NotRequired[str],
    'session': NotRequired[str],
    'short_title': NotRequired[str],
    'slug': NotRequired[str],
    'squad': NotRequired[list[dict[str, Any]]],
    'title': NotRequired[str],
    'toss_decision': NotRequired[str],
    'toss_won_by': NotRequired[str],
    'updated_at': NotRequired[int],
    'venue': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaCricketCommentaryResponseDoc = TypedDict('ModelPublicnewsSportskeedaCricketCommentaryResponseDoc', {
    'data': NotRequired[ModelSportskeedaCricketCommentaryResponse],
}, total=False)

ModelSportskeedaCricketCommentaryResponse = TypedDict('ModelSportskeedaCricketCommentaryResponse', {
    'commentary': NotRequired[list[dict[str, Any]]],
    'count': NotRequired[int],
    'cursor': NotRequired[str],
    'language': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaCollegeBasketballScheduleOptionsResponseDoc = TypedDict('ModelPublicnewsSportskeedaCollegeBasketballScheduleOptionsResponseDoc', {
    'data': NotRequired[ModelSportskeedaCollegeBasketballScheduleOptionsResponse],
}, total=False)

ModelSportskeedaCollegeBasketballScheduleOptionsResponse = TypedDict('ModelSportskeedaCollegeBasketballScheduleOptionsResponse', {
    'conference_filter_supported': NotRequired[bool],
    'date': NotRequired[str],
    'date_end': NotRequired[str],
    'date_start': NotRequired[str],
    'season': NotRequired[int],
    'season_name': NotRequired[str],
    'seasons': NotRequired[list[int]],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaCollegeBasketballScheduleResponseDoc = TypedDict('ModelPublicnewsSportskeedaCollegeBasketballScheduleResponseDoc', {
    'data': NotRequired[ModelSportskeedaCollegeBasketballScheduleResponse],
}, total=False)

ModelSportskeedaCollegeBasketballScheduleResponse = TypedDict('ModelSportskeedaCollegeBasketballScheduleResponse', {
    'date': NotRequired[str],
    'games': NotRequired[list[ModelSportskeedaCollegeBasketballScheduleGame]],
    'season': NotRequired[int],
    'season_name': NotRequired[str],
    'status': NotRequired[Literal['ok', 'no_games']],
    'updated_at': NotRequired[str],
}, total=False)

ModelSportskeedaCollegeBasketballScheduleGame = TypedDict('ModelSportskeedaCollegeBasketballScheduleGame', {
    'away_team': NotRequired[ModelSportskeedaCollegeBasketballTeam],
    'end_date': NotRequired[str],
    'event_id': NotRequired[int],
    'event_type_id': NotRequired[int],
    'has_score': NotRequired[bool],
    'home_team': NotRequired[ModelSportskeedaCollegeBasketballTeam],
    'is_tba': NotRequired[bool],
    'loser_high': NotRequired[ModelSportskeedaCollegeBasketballLeader],
    'start_date': NotRequired[str],
    'status': NotRequired[str],
    'tv_stations': NotRequired[list[str]],
    'venue': NotRequired[ModelSportskeedaCollegeBasketballVenue],
    'winner_high': NotRequired[ModelSportskeedaCollegeBasketballLeader],
}, total=False)

ModelSportskeedaCollegeBasketballLeader = TypedDict('ModelSportskeedaCollegeBasketballLeader', {
    'player_id': NotRequired[int],
    'player_name': NotRequired[str],
    'player_slug': NotRequired[str],
    'value': NotRequired[int],
}, total=False)

ModelSportskeedaCollegeBasketballVenue = TypedDict('ModelSportskeedaCollegeBasketballVenue', {
    'city': NotRequired[str],
    'country': NotRequired[ModelSportskeedaCollegeBasketballLocation],
    'name': NotRequired[str],
    'state': NotRequired[ModelSportskeedaCollegeBasketballLocation],
}, total=False)

ModelSportskeedaCollegeBasketballLocation = TypedDict('ModelSportskeedaCollegeBasketballLocation', {
    'abbreviation': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSportskeedaCollegeBasketballTeam = TypedDict('ModelSportskeedaCollegeBasketballTeam', {
    'abbr': NotRequired[str],
    'conference': NotRequired[ModelSportskeedaCollegeBasketballConference],
    'division': NotRequired[ModelSportskeedaCollegeBasketballDivision],
    'is_winner': NotRequired[bool],
    'location': NotRequired[str],
    'location_type': NotRequired[str],
    'nickname': NotRequired[str],
    'score': NotRequired[int],
    'team_id': NotRequired[int],
    'team_name': NotRequired[str],
    'team_slug': NotRequired[str],
}, total=False)

ModelSportskeedaCollegeBasketballDivision = TypedDict('ModelSportskeedaCollegeBasketballDivision', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelSportskeedaCollegeBasketballConference = TypedDict('ModelSportskeedaCollegeBasketballConference', {
    'abbr': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPublicnewsSportskeedaAuthorResponseDoc = TypedDict('ModelPublicnewsSportskeedaAuthorResponseDoc', {
    'data': NotRequired[ModelSportskeedaAuthorResponse],
}, total=False)

ModelSportskeedaAuthorResponse = TypedDict('ModelSportskeedaAuthorResponse', {
    'articles': NotRequired[list[ModelNewsplatformHeadlineItem]],
    'biography': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'role': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPublicnewsArticleResponseDoc = TypedDict('ModelPublicnewsArticleResponseDoc', {
    'data': NotRequired[ModelNewsplatformArticleResponse],
}, total=False)

ModelNewsplatformArticleResponse = TypedDict('ModelNewsplatformArticleResponse', {
    'authors': NotRequired[list[str]],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'paragraphs': NotRequired[list[str]],
    'paywalled': NotRequired[bool],
    'published_at': NotRequired[str],
    'section': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaArticleResponse = ModelPublicnewsArticleResponseDoc
SportskeedaArticleParams = TypedDict('SportskeedaArticleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaAuthorResponse = ModelPublicnewsSportskeedaAuthorResponseDoc
SportskeedaAuthorParams = TypedDict('SportskeedaAuthorParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaCollegeBasketballScheduleResponse = ModelPublicnewsSportskeedaCollegeBasketballScheduleResponseDoc
SportskeedaCollegeBasketballScheduleParams = TypedDict('SportskeedaCollegeBasketballScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': Required[str],
    'season': Required[int],
}, total=False)

SportskeedaCollegeBasketballScheduleOptionsResponse = ModelPublicnewsSportskeedaCollegeBasketballScheduleOptionsResponseDoc
SportskeedaCollegeBasketballScheduleOptionsParams = TypedDict('SportskeedaCollegeBasketballScheduleOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
}, total=False)

SportskeedaCricketCommentaryResponse = ModelPublicnewsSportskeedaCricketCommentaryResponseDoc
SportskeedaCricketCommentaryParams = TypedDict('SportskeedaCricketCommentaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'cursor': NotRequired[str],
    'language': NotRequired[Literal['en', 'hi', 'ta', 'te', 'bho']],
}, total=False)

SportskeedaCricketMatchResponse = ModelPublicnewsSportskeedaCricketMatchResponseDoc
SportskeedaCricketMatchParams = TypedDict('SportskeedaCricketMatchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaDepthChartResponse = ModelPublicnewsSportskeedaDepthChartResponseDoc
SportskeedaDepthChartParams = TypedDict('SportskeedaDepthChartParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[Literal['nfl/depth-chart']],
}, total=False)

SportskeedaDraftPicksResponse = ModelPublicnewsSportskeedaDraftPicksResponseDoc
SportskeedaDraftPicksParams = TypedDict('SportskeedaDraftPicksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'year': NotRequired[int],
    'round': NotRequired[str],
    'position': NotRequired[str],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SportskeedaDraftPicksOptionsResponse = ModelPublicnewsSportskeedaDraftPicksOptionsResponseDoc
SportskeedaDraftPicksOptionsParams = TypedDict('SportskeedaDraftPicksOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaEventCalendarResponse = ModelPublicnewsSportskeedaEventCalendarResponseDoc
SportskeedaEventCalendarParams = TypedDict('SportskeedaEventCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['us', 'india']],
    'sport': NotRequired[Literal['NFL', 'Football', 'MLB', 'College Football', 'NBA', 'College Basketball', 'NHL', 'WNBA', 'Golf', 'Tennis', 'NASCAR', 'WWE', 'Boxing', 'UFC', 'MMA', 'Formula 1', 'College Baseball', 'IndyCar', 'AEW', 'MotoGP', 'Wrestling', 'Cricket', 'Table Tennis', 'Chess', 'Kabaddi', 'Hockey', 'Badminton', 'Athletics']],
    'month': NotRequired[list[Literal['2026-09', '2026-10', '2026-11', '2026-12']]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
}, total=False)

SportskeedaEventCalendarOptionsResponse = ModelPublicnewsSportskeedaEventCalendarOptionsResponseDoc
SportskeedaEventCalendarOptionsParams = TypedDict('SportskeedaEventCalendarOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SportskeedaFeedResponse = ModelPublicnewsSportskeedaFeedResponseDoc
SportskeedaFeedParams = TypedDict('SportskeedaFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

SportskeedaFootballDataResponse = ModelPublicnewsSportskeedaFootballDataResponseDoc
SportskeedaFootballDataParams = TypedDict('SportskeedaFootballDataParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event': Required[str],
    'matchday': NotRequired[str],
}, total=False)

SportskeedaFootballOptionsResponse = ModelPublicnewsSportskeedaFootballOptionsResponseDoc
SportskeedaFootballOptionsParams = TypedDict('SportskeedaFootballOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event': NotRequired[str],
}, total=False)

SportskeedaGuessingGameResponse = ModelPublicnewsSportskeedaGuessingGameResponseDoc
SportskeedaGuessingGameParams = TypedDict('SportskeedaGuessingGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[Literal['wwe/brainbuster-wwe-player-guessing-game', 'nfl/gridle-nfl-player-guessing-game']],
    'date': Required[str],
}, total=False)

SportskeedaGuessingGameEntitiesResponse = ModelPublicnewsSportskeedaGuessingGameEntitiesResponseDoc
SportskeedaGuessingGameEntitiesParams = TypedDict('SportskeedaGuessingGameEntitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[Literal['wwe/brainbuster-wwe-player-guessing-game', 'nfl/gridle-nfl-player-guessing-game']],
}, total=False)

SportskeedaGuessingGamesResponse = ModelPublicnewsSportskeedaGuessingGamesResponseDoc
SportskeedaGuessingGamesParams = TypedDict('SportskeedaGuessingGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SportskeedaNbaQueriesResponse = ModelPublicnewsSportskeedaNbaqueriesResponseDoc
SportskeedaNbaQueriesParams = TypedDict('SportskeedaNbaQueriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[Literal['player-stat', 'player-vs-team']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaNewsResponse = ModelPublicnewsNewsResponseDoc
SportskeedaNewsParams = TypedDict('SportskeedaNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SportskeedaPageDataResponse = ModelPublicnewsSportskeedaTablesResponseDoc
SportskeedaPageDataParams = TypedDict('SportskeedaPageDataParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'season': NotRequired[int],
    'type': NotRequired[str],
    'conference': NotRequired[Literal['all-conferences', 'all-fbs-i-a', 'atlantic-coast', 'big-ten', 'mid-american', 'pac-12', 'southeastern', 'independents-fbs', 'big-12', 'conference-usa', 'mountain-west', 'sun-belt', 'aac', 'all-fcs-i-aa', 'big-sky', 'missouri-valley', 'ivy-league', 'mid-eastern-athletic', 'ohio-valley', 'patriot-league', 'pioneer-league', 'southern', 'southland', 'swac', 'northeast', 'independents-fcs', 'big-south', 'caa', 'united-athletic']],
}, total=False)

SportskeedaPageOptionsResponse = ModelPublicnewsSportskeedaPageOptionsResponseDoc
SportskeedaPageOptionsParams = TypedDict('SportskeedaPageOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaPlayerStatsResponse = ModelPublicnewsSportskeedaPlayerStatsResponseDoc
SportskeedaPlayerStatsParams = TypedDict('SportskeedaPlayerStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'event_type': NotRequired[Literal['0', '1', '2', '3']],
}, total=False)

SportskeedaProfileResponse = ModelPublicnewsSportskeedaProfileResponseDoc
SportskeedaProfileParams = TypedDict('SportskeedaProfileParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaQuizResponse = ModelPublicnewsSportskeedaQuizResponseDoc
SportskeedaQuizParams = TypedDict('SportskeedaQuizParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaQuizCategoriesResponse = ModelPublicnewsSportskeedaQuizCategoriesResponseDoc
SportskeedaQuizCategoriesParams = TypedDict('SportskeedaQuizCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SportskeedaQuizzesResponse = ModelPublicnewsSportskeedaQuizzesResponseDoc
SportskeedaQuizzesParams = TypedDict('SportskeedaQuizzesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[Literal['anime/quiz', 'cricket/quiz', 'daily-soaps/quiz', 'esports/quiz', 'fortnite/quiz', 'minecraft/quiz', 'movies/quiz', 'pokemon/quiz', 'shows/quiz', 'tennis/quiz', 'wwe/quiz']],
}, total=False)

SportskeedaSalaryCapResponse = ModelPublicnewsSportskeedaSalaryCapResponseDoc
SportskeedaSalaryCapParams = TypedDict('SportskeedaSalaryCapParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'q': NotRequired[str],
    'sort_by': NotRequired[Literal['player', 'cap_number', 'cut_pre_june_1_dead_money', 'cut_pre_june_1_cap_saving', 'cut_post_june_1_dead_money', 'cut_post_june_1_cap_saving', 'trade_pre_june_1_dead_money', 'trade_pre_june_1_cap_saving', 'trade_post_june_1_dead_money', 'trade_post_june_1_cap_saving', 'restructure_cap_saving', 'extension_cap_saving']],
    'order': NotRequired[Literal['asc', 'desc']],
}, total=False)

SportskeedaScheduleResponse = ModelPublicnewsSportskeedaTablesResponseDoc
SportskeedaScheduleParams = TypedDict('SportskeedaScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaSectionsResponse = ModelPublicnewsSportskeedaSectionsResponseDoc
SportskeedaSectionsParams = TypedDict('SportskeedaSectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SportskeedaSitemapItemsResponse = ModelPublicnewsSportskeedaSitemapItemsResponseDoc
SportskeedaSitemapItemsParams = TypedDict('SportskeedaSitemapItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': NotRequired[str],
    'sitemap_url': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaSitemapsResponse = ModelPublicnewsSportskeedaSitemapsResponseDoc
SportskeedaSitemapsParams = TypedDict('SportskeedaSitemapsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SportskeedaStandingsResponse = ModelPublicnewsSportskeedaTablesResponseDoc
SportskeedaStandingsParams = TypedDict('SportskeedaStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'season': NotRequired[Literal[2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013]],
}, total=False)

SportskeedaStandingsOptionsResponse = ModelPublicnewsSportskeedaStandingsOptionsResponseDoc
SportskeedaStandingsOptionsParams = TypedDict('SportskeedaStandingsOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'season': NotRequired[Literal[2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013]],
}, total=False)

SportskeedaTaxonomySearchResponse = ModelPublicnewsSportskeedaTaxonomySearchResponseDoc
SportskeedaTaxonomySearchParams = TypedDict('SportskeedaTaxonomySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

SportskeedaTopicResponse = ModelPublicnewsSportskeedaTopicResponseDoc
SportskeedaTopicParams = TypedDict('SportskeedaTopicParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaTradeValuesResponse = ModelPublicnewsSportskeedaTradeValuesResponseDoc
SportskeedaTradeValuesParams = TypedDict('SportskeedaTradeValuesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[Literal['nfl/fantasy-football-trade-value-charts', 'nfl/dynasty-trade-value-charts']],
    'position': NotRequired[Literal['All', 'QB', 'RB', 'WR', 'TE']],
    'scoring': NotRequired[Literal['ppr', 'non_ppr', '0.5_ppr']],
    'superflex': NotRequired[bool],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaTransactionsResponse = ModelPublicnewsSportskeedaTransactionsResponseDoc
SportskeedaTransactionsParams = TypedDict('SportskeedaTransactionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': NotRequired[str],
    'season': NotRequired[Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026]],
    'month': Required[Literal['022020', '032020', '042020', '052020', '062020', '072020', '082020', '092020', '102020', '112020', '122020', '012021', '022021', '032021', '042021', '052021', '062021', '072021', '082021', '092021', '102021', '112021', '122021', '012022', '022022', '032022', '042022', '052022', '062022', '072022', '082022', '092022', '102022', '112022', '122022', '012023', '022023', '032023', '042023', '052023', '062023', '072023', '082023', '092023', '102023', '112023', '122023', '012024', '022024', '032024', '042024', '052024', '062024', '072024', '082024', '092024', '102024', '112024', '122024', '012025', '022025', '032025', '042025', '052025', '062025', '072025', '082025', '092025', '102025', '112025', '122025', '012026', '022026', '032026', '042026', '052026', '062026', '072026', '082026', '092026']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SportskeedaTransactionsOptionsResponse = ModelPublicnewsSportskeedaTransactionsOptionsResponseDoc
SportskeedaTransactionsOptionsParams = TypedDict('SportskeedaTransactionsOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026]],
}, total=False)

SportskeedaVideoResponse = ModelPublicnewsSportskeedaVideoResponseDoc
SportskeedaVideoParams = TypedDict('SportskeedaVideoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaVideosResponse = ModelPublicnewsSportskeedaVideosResponseDoc
SportskeedaVideosParams = TypedDict('SportskeedaVideosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': NotRequired[str],
}, total=False)

SportskeedaWikiActivityResponse = ModelPublicnewsSportskeedaWikiActivityResponseDoc
SportskeedaWikiActivityParams = TypedDict('SportskeedaWikiActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'sort_by': NotRequired[Literal['author_name', 'updated_at']],
}, total=False)

SportskeedaWikiArticleResponse = ModelPublicnewsSportskeedaWikiArticleResponseDoc
SportskeedaWikiArticleParams = TypedDict('SportskeedaWikiArticleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

SportskeedaWikiCategoriesResponse = ModelPublicnewsSportskeedaWikiCategoriesResponseDoc
SportskeedaWikiCategoriesParams = TypedDict('SportskeedaWikiCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'wiki': Required[Literal['minecraft', 'terraria', 'naruto', 'tiktok', 'youtube', 'gta', 'one-piece', 'sk-communities']],
}, total=False)

SportskeedaWikiContributorsResponse = ModelPublicnewsSportskeedaWikiContributorsResponseDoc
SportskeedaWikiContributorsParams = TypedDict('SportskeedaWikiContributorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'sort_by': NotRequired[Literal['author_name', 'contributions', 'updated_at']],
}, total=False)

SportskeedaWikiIssuesResponse = ModelPublicnewsSportskeedaWikiIssuesResponseDoc
SportskeedaWikiIssuesParams = TypedDict('SportskeedaWikiIssuesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'status': NotRequired[Literal['opened', 'closed']],
}, total=False)

SportskeedaWikiOptionsResponse = ModelPublicnewsSportskeedaWikiOptionsResponseDoc
SportskeedaWikiOptionsParams = TypedDict('SportskeedaWikiOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SportskeedaWikiPagesResponse = ModelPublicnewsSportskeedaWikiPagesResponseDoc
SportskeedaWikiPagesParams = TypedDict('SportskeedaWikiPagesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'wiki': Required[Literal['minecraft', 'terraria', 'naruto', 'tiktok', 'youtube', 'gta', 'one-piece', 'sk-communities']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['ASC', 'DESC']],
    'sort_by': NotRequired[Literal['last_updated', 'page_size', 'ratings', 'issues_count']],
    'search': NotRequired[str],
}, total=False)

SportskeedaWikiSummaryResponse = ModelPublicnewsSportskeedaWikiSummaryResponseDoc
SportskeedaWikiSummaryParams = TypedDict('SportskeedaWikiSummaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

class SportskeedaGroup:
    @overload
    def article(self, **params: Unpack[SportskeedaArticleStreamParams]) -> BinaryIO: ...
    @overload
    def article(self, **params: Unpack[SportskeedaArticleTextResponseParams]) -> str: ...
    @overload
    def article(self, **params: Unpack[SportskeedaArticleDefaultParams]) -> SportskeedaArticleResponse: ...
    @overload
    def author(self, **params: Unpack[SportskeedaAuthorStreamParams]) -> BinaryIO: ...
    @overload
    def author(self, **params: Unpack[SportskeedaAuthorTextResponseParams]) -> str: ...
    @overload
    def author(self, **params: Unpack[SportskeedaAuthorDefaultParams]) -> SportskeedaAuthorResponse: ...
    @overload
    def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleTextResponseParams]) -> str: ...
    @overload
    def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleDefaultParams]) -> SportskeedaCollegeBasketballScheduleResponse: ...
    @overload
    def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsTextResponseParams]) -> str: ...
    @overload
    def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsDefaultParams]) -> SportskeedaCollegeBasketballScheduleOptionsResponse: ...
    @overload
    def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryStreamParams]) -> BinaryIO: ...
    @overload
    def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryTextResponseParams]) -> str: ...
    @overload
    def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryDefaultParams]) -> SportskeedaCricketCommentaryResponse: ...
    @overload
    def cricket_match(self, **params: Unpack[SportskeedaCricketMatchStreamParams]) -> BinaryIO: ...
    @overload
    def cricket_match(self, **params: Unpack[SportskeedaCricketMatchTextResponseParams]) -> str: ...
    @overload
    def cricket_match(self, **params: Unpack[SportskeedaCricketMatchDefaultParams]) -> SportskeedaCricketMatchResponse: ...
    @overload
    def depth_chart(self, **params: Unpack[SportskeedaDepthChartStreamParams]) -> BinaryIO: ...
    @overload
    def depth_chart(self, **params: Unpack[SportskeedaDepthChartTextResponseParams]) -> str: ...
    @overload
    def depth_chart(self, **params: Unpack[SportskeedaDepthChartDefaultParams]) -> SportskeedaDepthChartResponse: ...
    @overload
    def draft_picks(self, **params: Unpack[SportskeedaDraftPicksStreamParams]) -> BinaryIO: ...
    @overload
    def draft_picks(self, **params: Unpack[SportskeedaDraftPicksTextResponseParams]) -> str: ...
    @overload
    def draft_picks(self, **params: Unpack[SportskeedaDraftPicksDefaultParams]) -> SportskeedaDraftPicksResponse: ...
    @overload
    def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsTextResponseParams]) -> str: ...
    @overload
    def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsDefaultParams]) -> SportskeedaDraftPicksOptionsResponse: ...
    @overload
    def event_calendar(self, **params: Unpack[SportskeedaEventCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def event_calendar(self, **params: Unpack[SportskeedaEventCalendarTextResponseParams]) -> str: ...
    @overload
    def event_calendar(self, **params: Unpack[SportskeedaEventCalendarDefaultParams]) -> SportskeedaEventCalendarResponse: ...
    @overload
    def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsTextResponseParams]) -> str: ...
    @overload
    def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsDefaultParams]) -> SportskeedaEventCalendarOptionsResponse: ...
    @overload
    def feed(self, **params: Unpack[SportskeedaFeedStreamParams]) -> BinaryIO: ...
    @overload
    def feed(self, **params: Unpack[SportskeedaFeedTextResponseParams]) -> str: ...
    @overload
    def feed(self, **params: Unpack[SportskeedaFeedDefaultParams]) -> SportskeedaFeedResponse: ...
    @overload
    def football_data(self, **params: Unpack[SportskeedaFootballDataStreamParams]) -> BinaryIO: ...
    @overload
    def football_data(self, **params: Unpack[SportskeedaFootballDataTextResponseParams]) -> str: ...
    @overload
    def football_data(self, **params: Unpack[SportskeedaFootballDataDefaultParams]) -> SportskeedaFootballDataResponse: ...
    @overload
    def football_options(self, **params: Unpack[SportskeedaFootballOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def football_options(self, **params: Unpack[SportskeedaFootballOptionsTextResponseParams]) -> str: ...
    @overload
    def football_options(self, **params: Unpack[SportskeedaFootballOptionsDefaultParams]) -> SportskeedaFootballOptionsResponse: ...
    @overload
    def guessing_game(self, **params: Unpack[SportskeedaGuessingGameStreamParams]) -> BinaryIO: ...
    @overload
    def guessing_game(self, **params: Unpack[SportskeedaGuessingGameTextResponseParams]) -> str: ...
    @overload
    def guessing_game(self, **params: Unpack[SportskeedaGuessingGameDefaultParams]) -> SportskeedaGuessingGameResponse: ...
    @overload
    def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesStreamParams]) -> BinaryIO: ...
    @overload
    def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesTextResponseParams]) -> str: ...
    @overload
    def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesDefaultParams]) -> SportskeedaGuessingGameEntitiesResponse: ...
    @overload
    def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesStreamParams]) -> BinaryIO: ...
    @overload
    def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesTextResponseParams]) -> str: ...
    @overload
    def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesDefaultParams]) -> SportskeedaGuessingGamesResponse: ...
    @overload
    def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesStreamParams]) -> BinaryIO: ...
    @overload
    def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesTextResponseParams]) -> str: ...
    @overload
    def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesDefaultParams]) -> SportskeedaNbaQueriesResponse: ...
    @overload
    def news(self, **params: Unpack[SportskeedaNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[SportskeedaNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[SportskeedaNewsDefaultParams]) -> SportskeedaNewsResponse: ...
    @overload
    def page_data(self, **params: Unpack[SportskeedaPageDataStreamParams]) -> BinaryIO: ...
    @overload
    def page_data(self, **params: Unpack[SportskeedaPageDataTextResponseParams]) -> str: ...
    @overload
    def page_data(self, **params: Unpack[SportskeedaPageDataDefaultParams]) -> SportskeedaPageDataResponse: ...
    @overload
    def page_options(self, **params: Unpack[SportskeedaPageOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def page_options(self, **params: Unpack[SportskeedaPageOptionsTextResponseParams]) -> str: ...
    @overload
    def page_options(self, **params: Unpack[SportskeedaPageOptionsDefaultParams]) -> SportskeedaPageOptionsResponse: ...
    @overload
    def player_stats(self, **params: Unpack[SportskeedaPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    def player_stats(self, **params: Unpack[SportskeedaPlayerStatsTextResponseParams]) -> str: ...
    @overload
    def player_stats(self, **params: Unpack[SportskeedaPlayerStatsDefaultParams]) -> SportskeedaPlayerStatsResponse: ...
    @overload
    def profile(self, **params: Unpack[SportskeedaProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[SportskeedaProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[SportskeedaProfileDefaultParams]) -> SportskeedaProfileResponse: ...
    @overload
    def quiz(self, **params: Unpack[SportskeedaQuizStreamParams]) -> BinaryIO: ...
    @overload
    def quiz(self, **params: Unpack[SportskeedaQuizTextResponseParams]) -> str: ...
    @overload
    def quiz(self, **params: Unpack[SportskeedaQuizDefaultParams]) -> SportskeedaQuizResponse: ...
    @overload
    def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesTextResponseParams]) -> str: ...
    @overload
    def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesDefaultParams]) -> SportskeedaQuizCategoriesResponse: ...
    @overload
    def quizzes(self, **params: Unpack[SportskeedaQuizzesStreamParams]) -> BinaryIO: ...
    @overload
    def quizzes(self, **params: Unpack[SportskeedaQuizzesTextResponseParams]) -> str: ...
    @overload
    def quizzes(self, **params: Unpack[SportskeedaQuizzesDefaultParams]) -> SportskeedaQuizzesResponse: ...
    @overload
    def salary_cap(self, **params: Unpack[SportskeedaSalaryCapStreamParams]) -> BinaryIO: ...
    @overload
    def salary_cap(self, **params: Unpack[SportskeedaSalaryCapTextResponseParams]) -> str: ...
    @overload
    def salary_cap(self, **params: Unpack[SportskeedaSalaryCapDefaultParams]) -> SportskeedaSalaryCapResponse: ...
    @overload
    def schedule(self, **params: Unpack[SportskeedaScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[SportskeedaScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[SportskeedaScheduleDefaultParams]) -> SportskeedaScheduleResponse: ...
    @overload
    def sections(self, **params: Unpack[SportskeedaSectionsStreamParams]) -> BinaryIO: ...
    @overload
    def sections(self, **params: Unpack[SportskeedaSectionsTextResponseParams]) -> str: ...
    @overload
    def sections(self, **params: Unpack[SportskeedaSectionsDefaultParams]) -> SportskeedaSectionsResponse: ...
    @overload
    def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsTextResponseParams]) -> str: ...
    @overload
    def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsDefaultParams]) -> SportskeedaSitemapItemsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[SportskeedaSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[SportskeedaSitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[SportskeedaSitemapsDefaultParams]) -> SportskeedaSitemapsResponse: ...
    @overload
    def standings(self, **params: Unpack[SportskeedaStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[SportskeedaStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[SportskeedaStandingsDefaultParams]) -> SportskeedaStandingsResponse: ...
    @overload
    def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsTextResponseParams]) -> str: ...
    @overload
    def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsDefaultParams]) -> SportskeedaStandingsOptionsResponse: ...
    @overload
    def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchStreamParams]) -> BinaryIO: ...
    @overload
    def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchTextResponseParams]) -> str: ...
    @overload
    def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchDefaultParams]) -> SportskeedaTaxonomySearchResponse: ...
    @overload
    def topic(self, **params: Unpack[SportskeedaTopicStreamParams]) -> BinaryIO: ...
    @overload
    def topic(self, **params: Unpack[SportskeedaTopicTextResponseParams]) -> str: ...
    @overload
    def topic(self, **params: Unpack[SportskeedaTopicDefaultParams]) -> SportskeedaTopicResponse: ...
    @overload
    def trade_values(self, **params: Unpack[SportskeedaTradeValuesStreamParams]) -> BinaryIO: ...
    @overload
    def trade_values(self, **params: Unpack[SportskeedaTradeValuesTextResponseParams]) -> str: ...
    @overload
    def trade_values(self, **params: Unpack[SportskeedaTradeValuesDefaultParams]) -> SportskeedaTradeValuesResponse: ...
    @overload
    def transactions(self, **params: Unpack[SportskeedaTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    def transactions(self, **params: Unpack[SportskeedaTransactionsTextResponseParams]) -> str: ...
    @overload
    def transactions(self, **params: Unpack[SportskeedaTransactionsDefaultParams]) -> SportskeedaTransactionsResponse: ...
    @overload
    def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsTextResponseParams]) -> str: ...
    @overload
    def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsDefaultParams]) -> SportskeedaTransactionsOptionsResponse: ...
    @overload
    def video(self, **params: Unpack[SportskeedaVideoStreamParams]) -> BinaryIO: ...
    @overload
    def video(self, **params: Unpack[SportskeedaVideoTextResponseParams]) -> str: ...
    @overload
    def video(self, **params: Unpack[SportskeedaVideoDefaultParams]) -> SportskeedaVideoResponse: ...
    @overload
    def videos(self, **params: Unpack[SportskeedaVideosStreamParams]) -> BinaryIO: ...
    @overload
    def videos(self, **params: Unpack[SportskeedaVideosTextResponseParams]) -> str: ...
    @overload
    def videos(self, **params: Unpack[SportskeedaVideosDefaultParams]) -> SportskeedaVideosResponse: ...
    @overload
    def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityTextResponseParams]) -> str: ...
    @overload
    def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityDefaultParams]) -> SportskeedaWikiActivityResponse: ...
    @overload
    def wiki_article(self, **params: Unpack[SportskeedaWikiArticleStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_article(self, **params: Unpack[SportskeedaWikiArticleTextResponseParams]) -> str: ...
    @overload
    def wiki_article(self, **params: Unpack[SportskeedaWikiArticleDefaultParams]) -> SportskeedaWikiArticleResponse: ...
    @overload
    def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesTextResponseParams]) -> str: ...
    @overload
    def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesDefaultParams]) -> SportskeedaWikiCategoriesResponse: ...
    @overload
    def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsTextResponseParams]) -> str: ...
    @overload
    def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsDefaultParams]) -> SportskeedaWikiContributorsResponse: ...
    @overload
    def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesTextResponseParams]) -> str: ...
    @overload
    def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesDefaultParams]) -> SportskeedaWikiIssuesResponse: ...
    @overload
    def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsTextResponseParams]) -> str: ...
    @overload
    def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsDefaultParams]) -> SportskeedaWikiOptionsResponse: ...
    @overload
    def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesTextResponseParams]) -> str: ...
    @overload
    def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesDefaultParams]) -> SportskeedaWikiPagesResponse: ...
    @overload
    def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryTextResponseParams]) -> str: ...
    @overload
    def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryDefaultParams]) -> SportskeedaWikiSummaryResponse: ...

OperationId = Literal[
    'sportskeeda-article',
    'sportskeeda-author',
    'sportskeeda-college-basketball-schedule',
    'sportskeeda-college-basketball-schedule-options',
    'sportskeeda-cricket-commentary',
    'sportskeeda-cricket-match',
    'sportskeeda-depth-chart',
    'sportskeeda-draft-picks',
    'sportskeeda-draft-picks-options',
    'sportskeeda-event-calendar',
    'sportskeeda-event-calendar-options',
    'sportskeeda-feed',
    'sportskeeda-football-data',
    'sportskeeda-football-options',
    'sportskeeda-guessing-game',
    'sportskeeda-guessing-game-entities',
    'sportskeeda-guessing-games',
    'sportskeeda-nba-queries',
    'sportskeeda-news',
    'sportskeeda-page-data',
    'sportskeeda-page-options',
    'sportskeeda-player-stats',
    'sportskeeda-profile',
    'sportskeeda-quiz',
    'sportskeeda-quiz-categories',
    'sportskeeda-quizzes',
    'sportskeeda-salary-cap',
    'sportskeeda-schedule',
    'sportskeeda-sections',
    'sportskeeda-sitemap-items',
    'sportskeeda-sitemaps',
    'sportskeeda-standings',
    'sportskeeda-standings-options',
    'sportskeeda-taxonomy-search',
    'sportskeeda-topic',
    'sportskeeda-trade-values',
    'sportskeeda-transactions',
    'sportskeeda-transactions-options',
    'sportskeeda-video',
    'sportskeeda-videos',
    'sportskeeda-wiki-activity',
    'sportskeeda-wiki-article',
    'sportskeeda-wiki-categories',
    'sportskeeda-wiki-contributors',
    'sportskeeda-wiki-issues',
    'sportskeeda-wiki-options',
    'sportskeeda-wiki-pages',
    'sportskeeda-wiki-summary',
]

class CrawloraClient:
    sportskeeda: SportskeedaGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-article'],
        params: SportskeedaArticleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaArticleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-author'],
        params: SportskeedaAuthorParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaAuthorResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-college-basketball-schedule'],
        params: SportskeedaCollegeBasketballScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaCollegeBasketballScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-college-basketball-schedule-options'],
        params: SportskeedaCollegeBasketballScheduleOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaCollegeBasketballScheduleOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-cricket-commentary'],
        params: SportskeedaCricketCommentaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaCricketCommentaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-cricket-match'],
        params: SportskeedaCricketMatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaCricketMatchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-depth-chart'],
        params: SportskeedaDepthChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaDepthChartResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-draft-picks'],
        params: SportskeedaDraftPicksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaDraftPicksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-draft-picks-options'],
        params: SportskeedaDraftPicksOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaDraftPicksOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-event-calendar'],
        params: SportskeedaEventCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaEventCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-event-calendar-options'],
        params: SportskeedaEventCalendarOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaEventCalendarOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-feed'],
        params: SportskeedaFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-football-data'],
        params: SportskeedaFootballDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaFootballDataResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-football-options'],
        params: SportskeedaFootballOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaFootballOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-guessing-game'],
        params: SportskeedaGuessingGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaGuessingGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-guessing-game-entities'],
        params: SportskeedaGuessingGameEntitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaGuessingGameEntitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-guessing-games'],
        params: SportskeedaGuessingGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaGuessingGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-nba-queries'],
        params: SportskeedaNbaQueriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaNbaQueriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-news'],
        params: SportskeedaNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-page-data'],
        params: SportskeedaPageDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaPageDataResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-page-options'],
        params: SportskeedaPageOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaPageOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-player-stats'],
        params: SportskeedaPlayerStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaPlayerStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-profile'],
        params: SportskeedaProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaProfileResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-quiz'],
        params: SportskeedaQuizParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaQuizResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-quiz-categories'],
        params: SportskeedaQuizCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaQuizCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-quizzes'],
        params: SportskeedaQuizzesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaQuizzesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-salary-cap'],
        params: SportskeedaSalaryCapParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaSalaryCapResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-schedule'],
        params: SportskeedaScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-sections'],
        params: SportskeedaSectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaSectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-sitemap-items'],
        params: SportskeedaSitemapItemsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaSitemapItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-sitemaps'],
        params: SportskeedaSitemapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaSitemapsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-standings'],
        params: SportskeedaStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-standings-options'],
        params: SportskeedaStandingsOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaStandingsOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-taxonomy-search'],
        params: SportskeedaTaxonomySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTaxonomySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-topic'],
        params: SportskeedaTopicParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTopicResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-trade-values'],
        params: SportskeedaTradeValuesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTradeValuesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-transactions'],
        params: SportskeedaTransactionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTransactionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-transactions-options'],
        params: SportskeedaTransactionsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTransactionsOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-video'],
        params: SportskeedaVideoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaVideoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-videos'],
        params: SportskeedaVideosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaVideosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-wiki-activity'],
        params: SportskeedaWikiActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-wiki-article'],
        params: SportskeedaWikiArticleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiArticleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-wiki-categories'],
        params: SportskeedaWikiCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-wiki-contributors'],
        params: SportskeedaWikiContributorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiContributorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-wiki-issues'],
        params: SportskeedaWikiIssuesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiIssuesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-wiki-options'],
        params: SportskeedaWikiOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-wiki-pages'],
        params: SportskeedaWikiPagesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiPagesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sportskeeda-wiki-summary'],
        params: SportskeedaWikiSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiSummaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-article'],
        params: SportskeedaArticleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaArticleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-author'],
        params: SportskeedaAuthorParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaAuthorResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-college-basketball-schedule'],
        params: SportskeedaCollegeBasketballScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaCollegeBasketballScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-college-basketball-schedule-options'],
        params: SportskeedaCollegeBasketballScheduleOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaCollegeBasketballScheduleOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-cricket-commentary'],
        params: SportskeedaCricketCommentaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaCricketCommentaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-cricket-match'],
        params: SportskeedaCricketMatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaCricketMatchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-depth-chart'],
        params: SportskeedaDepthChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaDepthChartResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-draft-picks'],
        params: SportskeedaDraftPicksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaDraftPicksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-draft-picks-options'],
        params: SportskeedaDraftPicksOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaDraftPicksOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-event-calendar'],
        params: SportskeedaEventCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaEventCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-event-calendar-options'],
        params: SportskeedaEventCalendarOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaEventCalendarOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-feed'],
        params: SportskeedaFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-football-data'],
        params: SportskeedaFootballDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaFootballDataResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-football-options'],
        params: SportskeedaFootballOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaFootballOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-guessing-game'],
        params: SportskeedaGuessingGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaGuessingGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-guessing-game-entities'],
        params: SportskeedaGuessingGameEntitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaGuessingGameEntitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-guessing-games'],
        params: SportskeedaGuessingGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaGuessingGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-nba-queries'],
        params: SportskeedaNbaQueriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaNbaQueriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-news'],
        params: SportskeedaNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-page-data'],
        params: SportskeedaPageDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaPageDataResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-page-options'],
        params: SportskeedaPageOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaPageOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-player-stats'],
        params: SportskeedaPlayerStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaPlayerStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-profile'],
        params: SportskeedaProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaProfileResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-quiz'],
        params: SportskeedaQuizParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaQuizResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-quiz-categories'],
        params: SportskeedaQuizCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaQuizCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-quizzes'],
        params: SportskeedaQuizzesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaQuizzesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-salary-cap'],
        params: SportskeedaSalaryCapParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaSalaryCapResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-schedule'],
        params: SportskeedaScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-sections'],
        params: SportskeedaSectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaSectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-sitemap-items'],
        params: SportskeedaSitemapItemsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaSitemapItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-sitemaps'],
        params: SportskeedaSitemapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaSitemapsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-standings'],
        params: SportskeedaStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-standings-options'],
        params: SportskeedaStandingsOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaStandingsOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-taxonomy-search'],
        params: SportskeedaTaxonomySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTaxonomySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-topic'],
        params: SportskeedaTopicParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTopicResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-trade-values'],
        params: SportskeedaTradeValuesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTradeValuesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-transactions'],
        params: SportskeedaTransactionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTransactionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-transactions-options'],
        params: SportskeedaTransactionsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaTransactionsOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-video'],
        params: SportskeedaVideoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaVideoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-videos'],
        params: SportskeedaVideosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaVideosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-wiki-activity'],
        params: SportskeedaWikiActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-wiki-article'],
        params: SportskeedaWikiArticleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiArticleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-wiki-categories'],
        params: SportskeedaWikiCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-wiki-contributors'],
        params: SportskeedaWikiContributorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiContributorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-wiki-issues'],
        params: SportskeedaWikiIssuesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiIssuesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-wiki-options'],
        params: SportskeedaWikiOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-wiki-pages'],
        params: SportskeedaWikiPagesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiPagesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sportskeeda-wiki-summary'],
        params: SportskeedaWikiSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SportskeedaWikiSummaryResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SportskeedaClient(CrawloraClient):
    def __enter__(self) -> SportskeedaClient: ...
    @overload
    def article(self, **params: Unpack[SportskeedaArticleStreamParams]) -> BinaryIO: ...
    @overload
    def article(self, **params: Unpack[SportskeedaArticleTextResponseParams]) -> str: ...
    @overload
    def article(self, **params: Unpack[SportskeedaArticleDefaultParams]) -> SportskeedaArticleResponse: ...
    @overload
    def author(self, **params: Unpack[SportskeedaAuthorStreamParams]) -> BinaryIO: ...
    @overload
    def author(self, **params: Unpack[SportskeedaAuthorTextResponseParams]) -> str: ...
    @overload
    def author(self, **params: Unpack[SportskeedaAuthorDefaultParams]) -> SportskeedaAuthorResponse: ...
    @overload
    def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleTextResponseParams]) -> str: ...
    @overload
    def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleDefaultParams]) -> SportskeedaCollegeBasketballScheduleResponse: ...
    @overload
    def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsTextResponseParams]) -> str: ...
    @overload
    def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsDefaultParams]) -> SportskeedaCollegeBasketballScheduleOptionsResponse: ...
    @overload
    def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryStreamParams]) -> BinaryIO: ...
    @overload
    def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryTextResponseParams]) -> str: ...
    @overload
    def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryDefaultParams]) -> SportskeedaCricketCommentaryResponse: ...
    @overload
    def cricket_match(self, **params: Unpack[SportskeedaCricketMatchStreamParams]) -> BinaryIO: ...
    @overload
    def cricket_match(self, **params: Unpack[SportskeedaCricketMatchTextResponseParams]) -> str: ...
    @overload
    def cricket_match(self, **params: Unpack[SportskeedaCricketMatchDefaultParams]) -> SportskeedaCricketMatchResponse: ...
    @overload
    def depth_chart(self, **params: Unpack[SportskeedaDepthChartStreamParams]) -> BinaryIO: ...
    @overload
    def depth_chart(self, **params: Unpack[SportskeedaDepthChartTextResponseParams]) -> str: ...
    @overload
    def depth_chart(self, **params: Unpack[SportskeedaDepthChartDefaultParams]) -> SportskeedaDepthChartResponse: ...
    @overload
    def draft_picks(self, **params: Unpack[SportskeedaDraftPicksStreamParams]) -> BinaryIO: ...
    @overload
    def draft_picks(self, **params: Unpack[SportskeedaDraftPicksTextResponseParams]) -> str: ...
    @overload
    def draft_picks(self, **params: Unpack[SportskeedaDraftPicksDefaultParams]) -> SportskeedaDraftPicksResponse: ...
    @overload
    def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsTextResponseParams]) -> str: ...
    @overload
    def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsDefaultParams]) -> SportskeedaDraftPicksOptionsResponse: ...
    @overload
    def event_calendar(self, **params: Unpack[SportskeedaEventCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def event_calendar(self, **params: Unpack[SportskeedaEventCalendarTextResponseParams]) -> str: ...
    @overload
    def event_calendar(self, **params: Unpack[SportskeedaEventCalendarDefaultParams]) -> SportskeedaEventCalendarResponse: ...
    @overload
    def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsTextResponseParams]) -> str: ...
    @overload
    def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsDefaultParams]) -> SportskeedaEventCalendarOptionsResponse: ...
    @overload
    def feed(self, **params: Unpack[SportskeedaFeedStreamParams]) -> BinaryIO: ...
    @overload
    def feed(self, **params: Unpack[SportskeedaFeedTextResponseParams]) -> str: ...
    @overload
    def feed(self, **params: Unpack[SportskeedaFeedDefaultParams]) -> SportskeedaFeedResponse: ...
    @overload
    def football_data(self, **params: Unpack[SportskeedaFootballDataStreamParams]) -> BinaryIO: ...
    @overload
    def football_data(self, **params: Unpack[SportskeedaFootballDataTextResponseParams]) -> str: ...
    @overload
    def football_data(self, **params: Unpack[SportskeedaFootballDataDefaultParams]) -> SportskeedaFootballDataResponse: ...
    @overload
    def football_options(self, **params: Unpack[SportskeedaFootballOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def football_options(self, **params: Unpack[SportskeedaFootballOptionsTextResponseParams]) -> str: ...
    @overload
    def football_options(self, **params: Unpack[SportskeedaFootballOptionsDefaultParams]) -> SportskeedaFootballOptionsResponse: ...
    @overload
    def guessing_game(self, **params: Unpack[SportskeedaGuessingGameStreamParams]) -> BinaryIO: ...
    @overload
    def guessing_game(self, **params: Unpack[SportskeedaGuessingGameTextResponseParams]) -> str: ...
    @overload
    def guessing_game(self, **params: Unpack[SportskeedaGuessingGameDefaultParams]) -> SportskeedaGuessingGameResponse: ...
    @overload
    def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesStreamParams]) -> BinaryIO: ...
    @overload
    def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesTextResponseParams]) -> str: ...
    @overload
    def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesDefaultParams]) -> SportskeedaGuessingGameEntitiesResponse: ...
    @overload
    def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesStreamParams]) -> BinaryIO: ...
    @overload
    def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesTextResponseParams]) -> str: ...
    @overload
    def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesDefaultParams]) -> SportskeedaGuessingGamesResponse: ...
    @overload
    def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesStreamParams]) -> BinaryIO: ...
    @overload
    def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesTextResponseParams]) -> str: ...
    @overload
    def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesDefaultParams]) -> SportskeedaNbaQueriesResponse: ...
    @overload
    def news(self, **params: Unpack[SportskeedaNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[SportskeedaNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[SportskeedaNewsDefaultParams]) -> SportskeedaNewsResponse: ...
    @overload
    def page_data(self, **params: Unpack[SportskeedaPageDataStreamParams]) -> BinaryIO: ...
    @overload
    def page_data(self, **params: Unpack[SportskeedaPageDataTextResponseParams]) -> str: ...
    @overload
    def page_data(self, **params: Unpack[SportskeedaPageDataDefaultParams]) -> SportskeedaPageDataResponse: ...
    @overload
    def page_options(self, **params: Unpack[SportskeedaPageOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def page_options(self, **params: Unpack[SportskeedaPageOptionsTextResponseParams]) -> str: ...
    @overload
    def page_options(self, **params: Unpack[SportskeedaPageOptionsDefaultParams]) -> SportskeedaPageOptionsResponse: ...
    @overload
    def player_stats(self, **params: Unpack[SportskeedaPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    def player_stats(self, **params: Unpack[SportskeedaPlayerStatsTextResponseParams]) -> str: ...
    @overload
    def player_stats(self, **params: Unpack[SportskeedaPlayerStatsDefaultParams]) -> SportskeedaPlayerStatsResponse: ...
    @overload
    def profile(self, **params: Unpack[SportskeedaProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[SportskeedaProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[SportskeedaProfileDefaultParams]) -> SportskeedaProfileResponse: ...
    @overload
    def quiz(self, **params: Unpack[SportskeedaQuizStreamParams]) -> BinaryIO: ...
    @overload
    def quiz(self, **params: Unpack[SportskeedaQuizTextResponseParams]) -> str: ...
    @overload
    def quiz(self, **params: Unpack[SportskeedaQuizDefaultParams]) -> SportskeedaQuizResponse: ...
    @overload
    def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesTextResponseParams]) -> str: ...
    @overload
    def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesDefaultParams]) -> SportskeedaQuizCategoriesResponse: ...
    @overload
    def quizzes(self, **params: Unpack[SportskeedaQuizzesStreamParams]) -> BinaryIO: ...
    @overload
    def quizzes(self, **params: Unpack[SportskeedaQuizzesTextResponseParams]) -> str: ...
    @overload
    def quizzes(self, **params: Unpack[SportskeedaQuizzesDefaultParams]) -> SportskeedaQuizzesResponse: ...
    @overload
    def salary_cap(self, **params: Unpack[SportskeedaSalaryCapStreamParams]) -> BinaryIO: ...
    @overload
    def salary_cap(self, **params: Unpack[SportskeedaSalaryCapTextResponseParams]) -> str: ...
    @overload
    def salary_cap(self, **params: Unpack[SportskeedaSalaryCapDefaultParams]) -> SportskeedaSalaryCapResponse: ...
    @overload
    def schedule(self, **params: Unpack[SportskeedaScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[SportskeedaScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[SportskeedaScheduleDefaultParams]) -> SportskeedaScheduleResponse: ...
    @overload
    def sections(self, **params: Unpack[SportskeedaSectionsStreamParams]) -> BinaryIO: ...
    @overload
    def sections(self, **params: Unpack[SportskeedaSectionsTextResponseParams]) -> str: ...
    @overload
    def sections(self, **params: Unpack[SportskeedaSectionsDefaultParams]) -> SportskeedaSectionsResponse: ...
    @overload
    def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsTextResponseParams]) -> str: ...
    @overload
    def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsDefaultParams]) -> SportskeedaSitemapItemsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[SportskeedaSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[SportskeedaSitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[SportskeedaSitemapsDefaultParams]) -> SportskeedaSitemapsResponse: ...
    @overload
    def standings(self, **params: Unpack[SportskeedaStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[SportskeedaStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[SportskeedaStandingsDefaultParams]) -> SportskeedaStandingsResponse: ...
    @overload
    def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsTextResponseParams]) -> str: ...
    @overload
    def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsDefaultParams]) -> SportskeedaStandingsOptionsResponse: ...
    @overload
    def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchStreamParams]) -> BinaryIO: ...
    @overload
    def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchTextResponseParams]) -> str: ...
    @overload
    def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchDefaultParams]) -> SportskeedaTaxonomySearchResponse: ...
    @overload
    def topic(self, **params: Unpack[SportskeedaTopicStreamParams]) -> BinaryIO: ...
    @overload
    def topic(self, **params: Unpack[SportskeedaTopicTextResponseParams]) -> str: ...
    @overload
    def topic(self, **params: Unpack[SportskeedaTopicDefaultParams]) -> SportskeedaTopicResponse: ...
    @overload
    def trade_values(self, **params: Unpack[SportskeedaTradeValuesStreamParams]) -> BinaryIO: ...
    @overload
    def trade_values(self, **params: Unpack[SportskeedaTradeValuesTextResponseParams]) -> str: ...
    @overload
    def trade_values(self, **params: Unpack[SportskeedaTradeValuesDefaultParams]) -> SportskeedaTradeValuesResponse: ...
    @overload
    def transactions(self, **params: Unpack[SportskeedaTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    def transactions(self, **params: Unpack[SportskeedaTransactionsTextResponseParams]) -> str: ...
    @overload
    def transactions(self, **params: Unpack[SportskeedaTransactionsDefaultParams]) -> SportskeedaTransactionsResponse: ...
    @overload
    def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsTextResponseParams]) -> str: ...
    @overload
    def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsDefaultParams]) -> SportskeedaTransactionsOptionsResponse: ...
    @overload
    def video(self, **params: Unpack[SportskeedaVideoStreamParams]) -> BinaryIO: ...
    @overload
    def video(self, **params: Unpack[SportskeedaVideoTextResponseParams]) -> str: ...
    @overload
    def video(self, **params: Unpack[SportskeedaVideoDefaultParams]) -> SportskeedaVideoResponse: ...
    @overload
    def videos(self, **params: Unpack[SportskeedaVideosStreamParams]) -> BinaryIO: ...
    @overload
    def videos(self, **params: Unpack[SportskeedaVideosTextResponseParams]) -> str: ...
    @overload
    def videos(self, **params: Unpack[SportskeedaVideosDefaultParams]) -> SportskeedaVideosResponse: ...
    @overload
    def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityTextResponseParams]) -> str: ...
    @overload
    def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityDefaultParams]) -> SportskeedaWikiActivityResponse: ...
    @overload
    def wiki_article(self, **params: Unpack[SportskeedaWikiArticleStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_article(self, **params: Unpack[SportskeedaWikiArticleTextResponseParams]) -> str: ...
    @overload
    def wiki_article(self, **params: Unpack[SportskeedaWikiArticleDefaultParams]) -> SportskeedaWikiArticleResponse: ...
    @overload
    def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesTextResponseParams]) -> str: ...
    @overload
    def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesDefaultParams]) -> SportskeedaWikiCategoriesResponse: ...
    @overload
    def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsTextResponseParams]) -> str: ...
    @overload
    def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsDefaultParams]) -> SportskeedaWikiContributorsResponse: ...
    @overload
    def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesTextResponseParams]) -> str: ...
    @overload
    def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesDefaultParams]) -> SportskeedaWikiIssuesResponse: ...
    @overload
    def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsTextResponseParams]) -> str: ...
    @overload
    def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsDefaultParams]) -> SportskeedaWikiOptionsResponse: ...
    @overload
    def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesTextResponseParams]) -> str: ...
    @overload
    def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesDefaultParams]) -> SportskeedaWikiPagesResponse: ...
    @overload
    def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryTextResponseParams]) -> str: ...
    @overload
    def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryDefaultParams]) -> SportskeedaWikiSummaryResponse: ...

class AsyncSportskeedaClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSportskeedaClient: ...
    sportskeeda: _AsyncSportskeedaGroup
    @overload
    async def article(self, **params: Unpack[SportskeedaArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def article(self, **params: Unpack[SportskeedaArticleTextResponseParams]) -> str: ...
    @overload
    async def article(self, **params: Unpack[SportskeedaArticleDefaultParams]) -> SportskeedaArticleResponse: ...
    @overload
    async def author(self, **params: Unpack[SportskeedaAuthorStreamParams]) -> BinaryIO: ...
    @overload
    async def author(self, **params: Unpack[SportskeedaAuthorTextResponseParams]) -> str: ...
    @overload
    async def author(self, **params: Unpack[SportskeedaAuthorDefaultParams]) -> SportskeedaAuthorResponse: ...
    @overload
    async def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleTextResponseParams]) -> str: ...
    @overload
    async def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleDefaultParams]) -> SportskeedaCollegeBasketballScheduleResponse: ...
    @overload
    async def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsTextResponseParams]) -> str: ...
    @overload
    async def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsDefaultParams]) -> SportskeedaCollegeBasketballScheduleOptionsResponse: ...
    @overload
    async def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryStreamParams]) -> BinaryIO: ...
    @overload
    async def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryTextResponseParams]) -> str: ...
    @overload
    async def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryDefaultParams]) -> SportskeedaCricketCommentaryResponse: ...
    @overload
    async def cricket_match(self, **params: Unpack[SportskeedaCricketMatchStreamParams]) -> BinaryIO: ...
    @overload
    async def cricket_match(self, **params: Unpack[SportskeedaCricketMatchTextResponseParams]) -> str: ...
    @overload
    async def cricket_match(self, **params: Unpack[SportskeedaCricketMatchDefaultParams]) -> SportskeedaCricketMatchResponse: ...
    @overload
    async def depth_chart(self, **params: Unpack[SportskeedaDepthChartStreamParams]) -> BinaryIO: ...
    @overload
    async def depth_chart(self, **params: Unpack[SportskeedaDepthChartTextResponseParams]) -> str: ...
    @overload
    async def depth_chart(self, **params: Unpack[SportskeedaDepthChartDefaultParams]) -> SportskeedaDepthChartResponse: ...
    @overload
    async def draft_picks(self, **params: Unpack[SportskeedaDraftPicksStreamParams]) -> BinaryIO: ...
    @overload
    async def draft_picks(self, **params: Unpack[SportskeedaDraftPicksTextResponseParams]) -> str: ...
    @overload
    async def draft_picks(self, **params: Unpack[SportskeedaDraftPicksDefaultParams]) -> SportskeedaDraftPicksResponse: ...
    @overload
    async def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsTextResponseParams]) -> str: ...
    @overload
    async def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsDefaultParams]) -> SportskeedaDraftPicksOptionsResponse: ...
    @overload
    async def event_calendar(self, **params: Unpack[SportskeedaEventCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def event_calendar(self, **params: Unpack[SportskeedaEventCalendarTextResponseParams]) -> str: ...
    @overload
    async def event_calendar(self, **params: Unpack[SportskeedaEventCalendarDefaultParams]) -> SportskeedaEventCalendarResponse: ...
    @overload
    async def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsTextResponseParams]) -> str: ...
    @overload
    async def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsDefaultParams]) -> SportskeedaEventCalendarOptionsResponse: ...
    @overload
    async def feed(self, **params: Unpack[SportskeedaFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def feed(self, **params: Unpack[SportskeedaFeedTextResponseParams]) -> str: ...
    @overload
    async def feed(self, **params: Unpack[SportskeedaFeedDefaultParams]) -> SportskeedaFeedResponse: ...
    @overload
    async def football_data(self, **params: Unpack[SportskeedaFootballDataStreamParams]) -> BinaryIO: ...
    @overload
    async def football_data(self, **params: Unpack[SportskeedaFootballDataTextResponseParams]) -> str: ...
    @overload
    async def football_data(self, **params: Unpack[SportskeedaFootballDataDefaultParams]) -> SportskeedaFootballDataResponse: ...
    @overload
    async def football_options(self, **params: Unpack[SportskeedaFootballOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def football_options(self, **params: Unpack[SportskeedaFootballOptionsTextResponseParams]) -> str: ...
    @overload
    async def football_options(self, **params: Unpack[SportskeedaFootballOptionsDefaultParams]) -> SportskeedaFootballOptionsResponse: ...
    @overload
    async def guessing_game(self, **params: Unpack[SportskeedaGuessingGameStreamParams]) -> BinaryIO: ...
    @overload
    async def guessing_game(self, **params: Unpack[SportskeedaGuessingGameTextResponseParams]) -> str: ...
    @overload
    async def guessing_game(self, **params: Unpack[SportskeedaGuessingGameDefaultParams]) -> SportskeedaGuessingGameResponse: ...
    @overload
    async def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesTextResponseParams]) -> str: ...
    @overload
    async def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesDefaultParams]) -> SportskeedaGuessingGameEntitiesResponse: ...
    @overload
    async def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesTextResponseParams]) -> str: ...
    @overload
    async def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesDefaultParams]) -> SportskeedaGuessingGamesResponse: ...
    @overload
    async def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesStreamParams]) -> BinaryIO: ...
    @overload
    async def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesTextResponseParams]) -> str: ...
    @overload
    async def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesDefaultParams]) -> SportskeedaNbaQueriesResponse: ...
    @overload
    async def news(self, **params: Unpack[SportskeedaNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[SportskeedaNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[SportskeedaNewsDefaultParams]) -> SportskeedaNewsResponse: ...
    @overload
    async def page_data(self, **params: Unpack[SportskeedaPageDataStreamParams]) -> BinaryIO: ...
    @overload
    async def page_data(self, **params: Unpack[SportskeedaPageDataTextResponseParams]) -> str: ...
    @overload
    async def page_data(self, **params: Unpack[SportskeedaPageDataDefaultParams]) -> SportskeedaPageDataResponse: ...
    @overload
    async def page_options(self, **params: Unpack[SportskeedaPageOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def page_options(self, **params: Unpack[SportskeedaPageOptionsTextResponseParams]) -> str: ...
    @overload
    async def page_options(self, **params: Unpack[SportskeedaPageOptionsDefaultParams]) -> SportskeedaPageOptionsResponse: ...
    @overload
    async def player_stats(self, **params: Unpack[SportskeedaPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_stats(self, **params: Unpack[SportskeedaPlayerStatsTextResponseParams]) -> str: ...
    @overload
    async def player_stats(self, **params: Unpack[SportskeedaPlayerStatsDefaultParams]) -> SportskeedaPlayerStatsResponse: ...
    @overload
    async def profile(self, **params: Unpack[SportskeedaProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[SportskeedaProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[SportskeedaProfileDefaultParams]) -> SportskeedaProfileResponse: ...
    @overload
    async def quiz(self, **params: Unpack[SportskeedaQuizStreamParams]) -> BinaryIO: ...
    @overload
    async def quiz(self, **params: Unpack[SportskeedaQuizTextResponseParams]) -> str: ...
    @overload
    async def quiz(self, **params: Unpack[SportskeedaQuizDefaultParams]) -> SportskeedaQuizResponse: ...
    @overload
    async def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesTextResponseParams]) -> str: ...
    @overload
    async def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesDefaultParams]) -> SportskeedaQuizCategoriesResponse: ...
    @overload
    async def quizzes(self, **params: Unpack[SportskeedaQuizzesStreamParams]) -> BinaryIO: ...
    @overload
    async def quizzes(self, **params: Unpack[SportskeedaQuizzesTextResponseParams]) -> str: ...
    @overload
    async def quizzes(self, **params: Unpack[SportskeedaQuizzesDefaultParams]) -> SportskeedaQuizzesResponse: ...
    @overload
    async def salary_cap(self, **params: Unpack[SportskeedaSalaryCapStreamParams]) -> BinaryIO: ...
    @overload
    async def salary_cap(self, **params: Unpack[SportskeedaSalaryCapTextResponseParams]) -> str: ...
    @overload
    async def salary_cap(self, **params: Unpack[SportskeedaSalaryCapDefaultParams]) -> SportskeedaSalaryCapResponse: ...
    @overload
    async def schedule(self, **params: Unpack[SportskeedaScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[SportskeedaScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[SportskeedaScheduleDefaultParams]) -> SportskeedaScheduleResponse: ...
    @overload
    async def sections(self, **params: Unpack[SportskeedaSectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sections(self, **params: Unpack[SportskeedaSectionsTextResponseParams]) -> str: ...
    @overload
    async def sections(self, **params: Unpack[SportskeedaSectionsDefaultParams]) -> SportskeedaSectionsResponse: ...
    @overload
    async def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsDefaultParams]) -> SportskeedaSitemapItemsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[SportskeedaSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[SportskeedaSitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[SportskeedaSitemapsDefaultParams]) -> SportskeedaSitemapsResponse: ...
    @overload
    async def standings(self, **params: Unpack[SportskeedaStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[SportskeedaStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[SportskeedaStandingsDefaultParams]) -> SportskeedaStandingsResponse: ...
    @overload
    async def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsTextResponseParams]) -> str: ...
    @overload
    async def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsDefaultParams]) -> SportskeedaStandingsOptionsResponse: ...
    @overload
    async def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchTextResponseParams]) -> str: ...
    @overload
    async def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchDefaultParams]) -> SportskeedaTaxonomySearchResponse: ...
    @overload
    async def topic(self, **params: Unpack[SportskeedaTopicStreamParams]) -> BinaryIO: ...
    @overload
    async def topic(self, **params: Unpack[SportskeedaTopicTextResponseParams]) -> str: ...
    @overload
    async def topic(self, **params: Unpack[SportskeedaTopicDefaultParams]) -> SportskeedaTopicResponse: ...
    @overload
    async def trade_values(self, **params: Unpack[SportskeedaTradeValuesStreamParams]) -> BinaryIO: ...
    @overload
    async def trade_values(self, **params: Unpack[SportskeedaTradeValuesTextResponseParams]) -> str: ...
    @overload
    async def trade_values(self, **params: Unpack[SportskeedaTradeValuesDefaultParams]) -> SportskeedaTradeValuesResponse: ...
    @overload
    async def transactions(self, **params: Unpack[SportskeedaTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    async def transactions(self, **params: Unpack[SportskeedaTransactionsTextResponseParams]) -> str: ...
    @overload
    async def transactions(self, **params: Unpack[SportskeedaTransactionsDefaultParams]) -> SportskeedaTransactionsResponse: ...
    @overload
    async def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsTextResponseParams]) -> str: ...
    @overload
    async def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsDefaultParams]) -> SportskeedaTransactionsOptionsResponse: ...
    @overload
    async def video(self, **params: Unpack[SportskeedaVideoStreamParams]) -> BinaryIO: ...
    @overload
    async def video(self, **params: Unpack[SportskeedaVideoTextResponseParams]) -> str: ...
    @overload
    async def video(self, **params: Unpack[SportskeedaVideoDefaultParams]) -> SportskeedaVideoResponse: ...
    @overload
    async def videos(self, **params: Unpack[SportskeedaVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def videos(self, **params: Unpack[SportskeedaVideosTextResponseParams]) -> str: ...
    @overload
    async def videos(self, **params: Unpack[SportskeedaVideosDefaultParams]) -> SportskeedaVideosResponse: ...
    @overload
    async def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityTextResponseParams]) -> str: ...
    @overload
    async def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityDefaultParams]) -> SportskeedaWikiActivityResponse: ...
    @overload
    async def wiki_article(self, **params: Unpack[SportskeedaWikiArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_article(self, **params: Unpack[SportskeedaWikiArticleTextResponseParams]) -> str: ...
    @overload
    async def wiki_article(self, **params: Unpack[SportskeedaWikiArticleDefaultParams]) -> SportskeedaWikiArticleResponse: ...
    @overload
    async def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesTextResponseParams]) -> str: ...
    @overload
    async def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesDefaultParams]) -> SportskeedaWikiCategoriesResponse: ...
    @overload
    async def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsTextResponseParams]) -> str: ...
    @overload
    async def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsDefaultParams]) -> SportskeedaWikiContributorsResponse: ...
    @overload
    async def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesTextResponseParams]) -> str: ...
    @overload
    async def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesDefaultParams]) -> SportskeedaWikiIssuesResponse: ...
    @overload
    async def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsTextResponseParams]) -> str: ...
    @overload
    async def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsDefaultParams]) -> SportskeedaWikiOptionsResponse: ...
    @overload
    async def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesTextResponseParams]) -> str: ...
    @overload
    async def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesDefaultParams]) -> SportskeedaWikiPagesResponse: ...
    @overload
    async def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryTextResponseParams]) -> str: ...
    @overload
    async def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryDefaultParams]) -> SportskeedaWikiSummaryResponse: ...

class _AsyncSportskeedaGroup:
    @overload
    async def article(self, **params: Unpack[SportskeedaArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def article(self, **params: Unpack[SportskeedaArticleTextResponseParams]) -> str: ...
    @overload
    async def article(self, **params: Unpack[SportskeedaArticleDefaultParams]) -> SportskeedaArticleResponse: ...
    @overload
    async def author(self, **params: Unpack[SportskeedaAuthorStreamParams]) -> BinaryIO: ...
    @overload
    async def author(self, **params: Unpack[SportskeedaAuthorTextResponseParams]) -> str: ...
    @overload
    async def author(self, **params: Unpack[SportskeedaAuthorDefaultParams]) -> SportskeedaAuthorResponse: ...
    @overload
    async def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleTextResponseParams]) -> str: ...
    @overload
    async def college_basketball_schedule(self, **params: Unpack[SportskeedaCollegeBasketballScheduleDefaultParams]) -> SportskeedaCollegeBasketballScheduleResponse: ...
    @overload
    async def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsTextResponseParams]) -> str: ...
    @overload
    async def college_basketball_schedule_options(self, **params: Unpack[SportskeedaCollegeBasketballScheduleOptionsDefaultParams]) -> SportskeedaCollegeBasketballScheduleOptionsResponse: ...
    @overload
    async def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryStreamParams]) -> BinaryIO: ...
    @overload
    async def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryTextResponseParams]) -> str: ...
    @overload
    async def cricket_commentary(self, **params: Unpack[SportskeedaCricketCommentaryDefaultParams]) -> SportskeedaCricketCommentaryResponse: ...
    @overload
    async def cricket_match(self, **params: Unpack[SportskeedaCricketMatchStreamParams]) -> BinaryIO: ...
    @overload
    async def cricket_match(self, **params: Unpack[SportskeedaCricketMatchTextResponseParams]) -> str: ...
    @overload
    async def cricket_match(self, **params: Unpack[SportskeedaCricketMatchDefaultParams]) -> SportskeedaCricketMatchResponse: ...
    @overload
    async def depth_chart(self, **params: Unpack[SportskeedaDepthChartStreamParams]) -> BinaryIO: ...
    @overload
    async def depth_chart(self, **params: Unpack[SportskeedaDepthChartTextResponseParams]) -> str: ...
    @overload
    async def depth_chart(self, **params: Unpack[SportskeedaDepthChartDefaultParams]) -> SportskeedaDepthChartResponse: ...
    @overload
    async def draft_picks(self, **params: Unpack[SportskeedaDraftPicksStreamParams]) -> BinaryIO: ...
    @overload
    async def draft_picks(self, **params: Unpack[SportskeedaDraftPicksTextResponseParams]) -> str: ...
    @overload
    async def draft_picks(self, **params: Unpack[SportskeedaDraftPicksDefaultParams]) -> SportskeedaDraftPicksResponse: ...
    @overload
    async def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsTextResponseParams]) -> str: ...
    @overload
    async def draft_picks_options(self, **params: Unpack[SportskeedaDraftPicksOptionsDefaultParams]) -> SportskeedaDraftPicksOptionsResponse: ...
    @overload
    async def event_calendar(self, **params: Unpack[SportskeedaEventCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def event_calendar(self, **params: Unpack[SportskeedaEventCalendarTextResponseParams]) -> str: ...
    @overload
    async def event_calendar(self, **params: Unpack[SportskeedaEventCalendarDefaultParams]) -> SportskeedaEventCalendarResponse: ...
    @overload
    async def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsTextResponseParams]) -> str: ...
    @overload
    async def event_calendar_options(self, **params: Unpack[SportskeedaEventCalendarOptionsDefaultParams]) -> SportskeedaEventCalendarOptionsResponse: ...
    @overload
    async def feed(self, **params: Unpack[SportskeedaFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def feed(self, **params: Unpack[SportskeedaFeedTextResponseParams]) -> str: ...
    @overload
    async def feed(self, **params: Unpack[SportskeedaFeedDefaultParams]) -> SportskeedaFeedResponse: ...
    @overload
    async def football_data(self, **params: Unpack[SportskeedaFootballDataStreamParams]) -> BinaryIO: ...
    @overload
    async def football_data(self, **params: Unpack[SportskeedaFootballDataTextResponseParams]) -> str: ...
    @overload
    async def football_data(self, **params: Unpack[SportskeedaFootballDataDefaultParams]) -> SportskeedaFootballDataResponse: ...
    @overload
    async def football_options(self, **params: Unpack[SportskeedaFootballOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def football_options(self, **params: Unpack[SportskeedaFootballOptionsTextResponseParams]) -> str: ...
    @overload
    async def football_options(self, **params: Unpack[SportskeedaFootballOptionsDefaultParams]) -> SportskeedaFootballOptionsResponse: ...
    @overload
    async def guessing_game(self, **params: Unpack[SportskeedaGuessingGameStreamParams]) -> BinaryIO: ...
    @overload
    async def guessing_game(self, **params: Unpack[SportskeedaGuessingGameTextResponseParams]) -> str: ...
    @overload
    async def guessing_game(self, **params: Unpack[SportskeedaGuessingGameDefaultParams]) -> SportskeedaGuessingGameResponse: ...
    @overload
    async def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesTextResponseParams]) -> str: ...
    @overload
    async def guessing_game_entities(self, **params: Unpack[SportskeedaGuessingGameEntitiesDefaultParams]) -> SportskeedaGuessingGameEntitiesResponse: ...
    @overload
    async def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesTextResponseParams]) -> str: ...
    @overload
    async def guessing_games(self, **params: Unpack[SportskeedaGuessingGamesDefaultParams]) -> SportskeedaGuessingGamesResponse: ...
    @overload
    async def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesStreamParams]) -> BinaryIO: ...
    @overload
    async def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesTextResponseParams]) -> str: ...
    @overload
    async def nba_queries(self, **params: Unpack[SportskeedaNbaQueriesDefaultParams]) -> SportskeedaNbaQueriesResponse: ...
    @overload
    async def news(self, **params: Unpack[SportskeedaNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[SportskeedaNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[SportskeedaNewsDefaultParams]) -> SportskeedaNewsResponse: ...
    @overload
    async def page_data(self, **params: Unpack[SportskeedaPageDataStreamParams]) -> BinaryIO: ...
    @overload
    async def page_data(self, **params: Unpack[SportskeedaPageDataTextResponseParams]) -> str: ...
    @overload
    async def page_data(self, **params: Unpack[SportskeedaPageDataDefaultParams]) -> SportskeedaPageDataResponse: ...
    @overload
    async def page_options(self, **params: Unpack[SportskeedaPageOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def page_options(self, **params: Unpack[SportskeedaPageOptionsTextResponseParams]) -> str: ...
    @overload
    async def page_options(self, **params: Unpack[SportskeedaPageOptionsDefaultParams]) -> SportskeedaPageOptionsResponse: ...
    @overload
    async def player_stats(self, **params: Unpack[SportskeedaPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_stats(self, **params: Unpack[SportskeedaPlayerStatsTextResponseParams]) -> str: ...
    @overload
    async def player_stats(self, **params: Unpack[SportskeedaPlayerStatsDefaultParams]) -> SportskeedaPlayerStatsResponse: ...
    @overload
    async def profile(self, **params: Unpack[SportskeedaProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[SportskeedaProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[SportskeedaProfileDefaultParams]) -> SportskeedaProfileResponse: ...
    @overload
    async def quiz(self, **params: Unpack[SportskeedaQuizStreamParams]) -> BinaryIO: ...
    @overload
    async def quiz(self, **params: Unpack[SportskeedaQuizTextResponseParams]) -> str: ...
    @overload
    async def quiz(self, **params: Unpack[SportskeedaQuizDefaultParams]) -> SportskeedaQuizResponse: ...
    @overload
    async def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesTextResponseParams]) -> str: ...
    @overload
    async def quiz_categories(self, **params: Unpack[SportskeedaQuizCategoriesDefaultParams]) -> SportskeedaQuizCategoriesResponse: ...
    @overload
    async def quizzes(self, **params: Unpack[SportskeedaQuizzesStreamParams]) -> BinaryIO: ...
    @overload
    async def quizzes(self, **params: Unpack[SportskeedaQuizzesTextResponseParams]) -> str: ...
    @overload
    async def quizzes(self, **params: Unpack[SportskeedaQuizzesDefaultParams]) -> SportskeedaQuizzesResponse: ...
    @overload
    async def salary_cap(self, **params: Unpack[SportskeedaSalaryCapStreamParams]) -> BinaryIO: ...
    @overload
    async def salary_cap(self, **params: Unpack[SportskeedaSalaryCapTextResponseParams]) -> str: ...
    @overload
    async def salary_cap(self, **params: Unpack[SportskeedaSalaryCapDefaultParams]) -> SportskeedaSalaryCapResponse: ...
    @overload
    async def schedule(self, **params: Unpack[SportskeedaScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[SportskeedaScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[SportskeedaScheduleDefaultParams]) -> SportskeedaScheduleResponse: ...
    @overload
    async def sections(self, **params: Unpack[SportskeedaSectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sections(self, **params: Unpack[SportskeedaSectionsTextResponseParams]) -> str: ...
    @overload
    async def sections(self, **params: Unpack[SportskeedaSectionsDefaultParams]) -> SportskeedaSectionsResponse: ...
    @overload
    async def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_items(self, **params: Unpack[SportskeedaSitemapItemsDefaultParams]) -> SportskeedaSitemapItemsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[SportskeedaSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[SportskeedaSitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[SportskeedaSitemapsDefaultParams]) -> SportskeedaSitemapsResponse: ...
    @overload
    async def standings(self, **params: Unpack[SportskeedaStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[SportskeedaStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[SportskeedaStandingsDefaultParams]) -> SportskeedaStandingsResponse: ...
    @overload
    async def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsTextResponseParams]) -> str: ...
    @overload
    async def standings_options(self, **params: Unpack[SportskeedaStandingsOptionsDefaultParams]) -> SportskeedaStandingsOptionsResponse: ...
    @overload
    async def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchTextResponseParams]) -> str: ...
    @overload
    async def taxonomy_search(self, **params: Unpack[SportskeedaTaxonomySearchDefaultParams]) -> SportskeedaTaxonomySearchResponse: ...
    @overload
    async def topic(self, **params: Unpack[SportskeedaTopicStreamParams]) -> BinaryIO: ...
    @overload
    async def topic(self, **params: Unpack[SportskeedaTopicTextResponseParams]) -> str: ...
    @overload
    async def topic(self, **params: Unpack[SportskeedaTopicDefaultParams]) -> SportskeedaTopicResponse: ...
    @overload
    async def trade_values(self, **params: Unpack[SportskeedaTradeValuesStreamParams]) -> BinaryIO: ...
    @overload
    async def trade_values(self, **params: Unpack[SportskeedaTradeValuesTextResponseParams]) -> str: ...
    @overload
    async def trade_values(self, **params: Unpack[SportskeedaTradeValuesDefaultParams]) -> SportskeedaTradeValuesResponse: ...
    @overload
    async def transactions(self, **params: Unpack[SportskeedaTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    async def transactions(self, **params: Unpack[SportskeedaTransactionsTextResponseParams]) -> str: ...
    @overload
    async def transactions(self, **params: Unpack[SportskeedaTransactionsDefaultParams]) -> SportskeedaTransactionsResponse: ...
    @overload
    async def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsTextResponseParams]) -> str: ...
    @overload
    async def transactions_options(self, **params: Unpack[SportskeedaTransactionsOptionsDefaultParams]) -> SportskeedaTransactionsOptionsResponse: ...
    @overload
    async def video(self, **params: Unpack[SportskeedaVideoStreamParams]) -> BinaryIO: ...
    @overload
    async def video(self, **params: Unpack[SportskeedaVideoTextResponseParams]) -> str: ...
    @overload
    async def video(self, **params: Unpack[SportskeedaVideoDefaultParams]) -> SportskeedaVideoResponse: ...
    @overload
    async def videos(self, **params: Unpack[SportskeedaVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def videos(self, **params: Unpack[SportskeedaVideosTextResponseParams]) -> str: ...
    @overload
    async def videos(self, **params: Unpack[SportskeedaVideosDefaultParams]) -> SportskeedaVideosResponse: ...
    @overload
    async def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityTextResponseParams]) -> str: ...
    @overload
    async def wiki_activity(self, **params: Unpack[SportskeedaWikiActivityDefaultParams]) -> SportskeedaWikiActivityResponse: ...
    @overload
    async def wiki_article(self, **params: Unpack[SportskeedaWikiArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_article(self, **params: Unpack[SportskeedaWikiArticleTextResponseParams]) -> str: ...
    @overload
    async def wiki_article(self, **params: Unpack[SportskeedaWikiArticleDefaultParams]) -> SportskeedaWikiArticleResponse: ...
    @overload
    async def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesTextResponseParams]) -> str: ...
    @overload
    async def wiki_categories(self, **params: Unpack[SportskeedaWikiCategoriesDefaultParams]) -> SportskeedaWikiCategoriesResponse: ...
    @overload
    async def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsTextResponseParams]) -> str: ...
    @overload
    async def wiki_contributors(self, **params: Unpack[SportskeedaWikiContributorsDefaultParams]) -> SportskeedaWikiContributorsResponse: ...
    @overload
    async def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesTextResponseParams]) -> str: ...
    @overload
    async def wiki_issues(self, **params: Unpack[SportskeedaWikiIssuesDefaultParams]) -> SportskeedaWikiIssuesResponse: ...
    @overload
    async def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsTextResponseParams]) -> str: ...
    @overload
    async def wiki_options(self, **params: Unpack[SportskeedaWikiOptionsDefaultParams]) -> SportskeedaWikiOptionsResponse: ...
    @overload
    async def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesTextResponseParams]) -> str: ...
    @overload
    async def wiki_pages(self, **params: Unpack[SportskeedaWikiPagesDefaultParams]) -> SportskeedaWikiPagesResponse: ...
    @overload
    async def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryTextResponseParams]) -> str: ...
    @overload
    async def wiki_summary(self, **params: Unpack[SportskeedaWikiSummaryDefaultParams]) -> SportskeedaWikiSummaryResponse: ...

SportskeedaArticleDefaultParams = TypedDict('SportskeedaArticleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaArticleTextResponseParams = TypedDict('SportskeedaArticleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaArticleStreamParams = TypedDict('SportskeedaArticleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaAuthorDefaultParams = TypedDict('SportskeedaAuthorDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaAuthorTextResponseParams = TypedDict('SportskeedaAuthorTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaAuthorStreamParams = TypedDict('SportskeedaAuthorStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SportskeedaCollegeBasketballScheduleDefaultParams = TypedDict('SportskeedaCollegeBasketballScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': Required[str],
    'season': Required[int],
}, total=False)

SportskeedaCollegeBasketballScheduleTextResponseParams = TypedDict('SportskeedaCollegeBasketballScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': Required[str],
    'season': Required[int],
}, total=False)

SportskeedaCollegeBasketballScheduleStreamParams = TypedDict('SportskeedaCollegeBasketballScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': Required[str],
    'season': Required[int],
}, total=False)

SportskeedaCollegeBasketballScheduleOptionsDefaultParams = TypedDict('SportskeedaCollegeBasketballScheduleOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
}, total=False)

SportskeedaCollegeBasketballScheduleOptionsTextResponseParams = TypedDict('SportskeedaCollegeBasketballScheduleOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
}, total=False)

SportskeedaCollegeBasketballScheduleOptionsStreamParams = TypedDict('SportskeedaCollegeBasketballScheduleOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
}, total=False)

SportskeedaCricketCommentaryDefaultParams = TypedDict('SportskeedaCricketCommentaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'cursor': NotRequired[str],
    'language': NotRequired[Literal['en', 'hi', 'ta', 'te', 'bho']],
}, total=False)

SportskeedaCricketCommentaryTextResponseParams = TypedDict('SportskeedaCricketCommentaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'cursor': NotRequired[str],
    'language': NotRequired[Literal['en', 'hi', 'ta', 'te', 'bho']],
}, total=False)

SportskeedaCricketCommentaryStreamParams = TypedDict('SportskeedaCricketCommentaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'cursor': NotRequired[str],
    'language': NotRequired[Literal['en', 'hi', 'ta', 'te', 'bho']],
}, total=False)

SportskeedaCricketMatchDefaultParams = TypedDict('SportskeedaCricketMatchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaCricketMatchTextResponseParams = TypedDict('SportskeedaCricketMatchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaCricketMatchStreamParams = TypedDict('SportskeedaCricketMatchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaDepthChartDefaultParams = TypedDict('SportskeedaDepthChartDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[Literal['nfl/depth-chart']],
}, total=False)

SportskeedaDepthChartTextResponseParams = TypedDict('SportskeedaDepthChartTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[Literal['nfl/depth-chart']],
}, total=False)

SportskeedaDepthChartStreamParams = TypedDict('SportskeedaDepthChartStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[Literal['nfl/depth-chart']],
}, total=False)

SportskeedaDraftPicksDefaultParams = TypedDict('SportskeedaDraftPicksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'year': NotRequired[int],
    'round': NotRequired[str],
    'position': NotRequired[str],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SportskeedaDraftPicksTextResponseParams = TypedDict('SportskeedaDraftPicksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'year': NotRequired[int],
    'round': NotRequired[str],
    'position': NotRequired[str],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SportskeedaDraftPicksStreamParams = TypedDict('SportskeedaDraftPicksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'year': NotRequired[int],
    'round': NotRequired[str],
    'position': NotRequired[str],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SportskeedaDraftPicksOptionsDefaultParams = TypedDict('SportskeedaDraftPicksOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaDraftPicksOptionsTextResponseParams = TypedDict('SportskeedaDraftPicksOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaDraftPicksOptionsStreamParams = TypedDict('SportskeedaDraftPicksOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaEventCalendarDefaultParams = TypedDict('SportskeedaEventCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['us', 'india']],
    'sport': NotRequired[Literal['NFL', 'Football', 'MLB', 'College Football', 'NBA', 'College Basketball', 'NHL', 'WNBA', 'Golf', 'Tennis', 'NASCAR', 'WWE', 'Boxing', 'UFC', 'MMA', 'Formula 1', 'College Baseball', 'IndyCar', 'AEW', 'MotoGP', 'Wrestling', 'Cricket', 'Table Tennis', 'Chess', 'Kabaddi', 'Hockey', 'Badminton', 'Athletics']],
    'month': NotRequired[list[Literal['2026-09', '2026-10', '2026-11', '2026-12']]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
}, total=False)

SportskeedaEventCalendarTextResponseParams = TypedDict('SportskeedaEventCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['us', 'india']],
    'sport': NotRequired[Literal['NFL', 'Football', 'MLB', 'College Football', 'NBA', 'College Basketball', 'NHL', 'WNBA', 'Golf', 'Tennis', 'NASCAR', 'WWE', 'Boxing', 'UFC', 'MMA', 'Formula 1', 'College Baseball', 'IndyCar', 'AEW', 'MotoGP', 'Wrestling', 'Cricket', 'Table Tennis', 'Chess', 'Kabaddi', 'Hockey', 'Badminton', 'Athletics']],
    'month': NotRequired[list[Literal['2026-09', '2026-10', '2026-11', '2026-12']]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
}, total=False)

SportskeedaEventCalendarStreamParams = TypedDict('SportskeedaEventCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['us', 'india']],
    'sport': NotRequired[Literal['NFL', 'Football', 'MLB', 'College Football', 'NBA', 'College Basketball', 'NHL', 'WNBA', 'Golf', 'Tennis', 'NASCAR', 'WWE', 'Boxing', 'UFC', 'MMA', 'Formula 1', 'College Baseball', 'IndyCar', 'AEW', 'MotoGP', 'Wrestling', 'Cricket', 'Table Tennis', 'Chess', 'Kabaddi', 'Hockey', 'Badminton', 'Athletics']],
    'month': NotRequired[list[Literal['2026-09', '2026-10', '2026-11', '2026-12']]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
}, total=False)

SportskeedaEventCalendarOptionsDefaultParams = TypedDict('SportskeedaEventCalendarOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SportskeedaEventCalendarOptionsTextResponseParams = TypedDict('SportskeedaEventCalendarOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SportskeedaEventCalendarOptionsStreamParams = TypedDict('SportskeedaEventCalendarOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SportskeedaFeedDefaultParams = TypedDict('SportskeedaFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

SportskeedaFeedTextResponseParams = TypedDict('SportskeedaFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

SportskeedaFeedStreamParams = TypedDict('SportskeedaFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

SportskeedaFootballDataDefaultParams = TypedDict('SportskeedaFootballDataDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event': Required[str],
    'matchday': NotRequired[str],
}, total=False)

SportskeedaFootballDataTextResponseParams = TypedDict('SportskeedaFootballDataTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event': Required[str],
    'matchday': NotRequired[str],
}, total=False)

SportskeedaFootballDataStreamParams = TypedDict('SportskeedaFootballDataStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event': Required[str],
    'matchday': NotRequired[str],
}, total=False)

SportskeedaFootballOptionsDefaultParams = TypedDict('SportskeedaFootballOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event': NotRequired[str],
}, total=False)

SportskeedaFootballOptionsTextResponseParams = TypedDict('SportskeedaFootballOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event': NotRequired[str],
}, total=False)

SportskeedaFootballOptionsStreamParams = TypedDict('SportskeedaFootballOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event': NotRequired[str],
}, total=False)

SportskeedaGuessingGameDefaultParams = TypedDict('SportskeedaGuessingGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[Literal['wwe/brainbuster-wwe-player-guessing-game', 'nfl/gridle-nfl-player-guessing-game']],
    'date': Required[str],
}, total=False)

SportskeedaGuessingGameTextResponseParams = TypedDict('SportskeedaGuessingGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[Literal['wwe/brainbuster-wwe-player-guessing-game', 'nfl/gridle-nfl-player-guessing-game']],
    'date': Required[str],
}, total=False)

SportskeedaGuessingGameStreamParams = TypedDict('SportskeedaGuessingGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[Literal['wwe/brainbuster-wwe-player-guessing-game', 'nfl/gridle-nfl-player-guessing-game']],
    'date': Required[str],
}, total=False)

SportskeedaGuessingGameEntitiesDefaultParams = TypedDict('SportskeedaGuessingGameEntitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[Literal['wwe/brainbuster-wwe-player-guessing-game', 'nfl/gridle-nfl-player-guessing-game']],
}, total=False)

SportskeedaGuessingGameEntitiesTextResponseParams = TypedDict('SportskeedaGuessingGameEntitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[Literal['wwe/brainbuster-wwe-player-guessing-game', 'nfl/gridle-nfl-player-guessing-game']],
}, total=False)

SportskeedaGuessingGameEntitiesStreamParams = TypedDict('SportskeedaGuessingGameEntitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[Literal['wwe/brainbuster-wwe-player-guessing-game', 'nfl/gridle-nfl-player-guessing-game']],
}, total=False)

SportskeedaGuessingGamesDefaultParams = TypedDict('SportskeedaGuessingGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SportskeedaGuessingGamesTextResponseParams = TypedDict('SportskeedaGuessingGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SportskeedaGuessingGamesStreamParams = TypedDict('SportskeedaGuessingGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SportskeedaNbaQueriesDefaultParams = TypedDict('SportskeedaNbaQueriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[Literal['player-stat', 'player-vs-team']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaNbaQueriesTextResponseParams = TypedDict('SportskeedaNbaQueriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[Literal['player-stat', 'player-vs-team']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaNbaQueriesStreamParams = TypedDict('SportskeedaNbaQueriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[Literal['player-stat', 'player-vs-team']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaNewsDefaultParams = TypedDict('SportskeedaNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SportskeedaNewsTextResponseParams = TypedDict('SportskeedaNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SportskeedaNewsStreamParams = TypedDict('SportskeedaNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SportskeedaPageDataDefaultParams = TypedDict('SportskeedaPageDataDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'season': NotRequired[int],
    'type': NotRequired[str],
    'conference': NotRequired[Literal['all-conferences', 'all-fbs-i-a', 'atlantic-coast', 'big-ten', 'mid-american', 'pac-12', 'southeastern', 'independents-fbs', 'big-12', 'conference-usa', 'mountain-west', 'sun-belt', 'aac', 'all-fcs-i-aa', 'big-sky', 'missouri-valley', 'ivy-league', 'mid-eastern-athletic', 'ohio-valley', 'patriot-league', 'pioneer-league', 'southern', 'southland', 'swac', 'northeast', 'independents-fcs', 'big-south', 'caa', 'united-athletic']],
}, total=False)

SportskeedaPageDataTextResponseParams = TypedDict('SportskeedaPageDataTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'season': NotRequired[int],
    'type': NotRequired[str],
    'conference': NotRequired[Literal['all-conferences', 'all-fbs-i-a', 'atlantic-coast', 'big-ten', 'mid-american', 'pac-12', 'southeastern', 'independents-fbs', 'big-12', 'conference-usa', 'mountain-west', 'sun-belt', 'aac', 'all-fcs-i-aa', 'big-sky', 'missouri-valley', 'ivy-league', 'mid-eastern-athletic', 'ohio-valley', 'patriot-league', 'pioneer-league', 'southern', 'southland', 'swac', 'northeast', 'independents-fcs', 'big-south', 'caa', 'united-athletic']],
}, total=False)

SportskeedaPageDataStreamParams = TypedDict('SportskeedaPageDataStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'season': NotRequired[int],
    'type': NotRequired[str],
    'conference': NotRequired[Literal['all-conferences', 'all-fbs-i-a', 'atlantic-coast', 'big-ten', 'mid-american', 'pac-12', 'southeastern', 'independents-fbs', 'big-12', 'conference-usa', 'mountain-west', 'sun-belt', 'aac', 'all-fcs-i-aa', 'big-sky', 'missouri-valley', 'ivy-league', 'mid-eastern-athletic', 'ohio-valley', 'patriot-league', 'pioneer-league', 'southern', 'southland', 'swac', 'northeast', 'independents-fcs', 'big-south', 'caa', 'united-athletic']],
}, total=False)

SportskeedaPageOptionsDefaultParams = TypedDict('SportskeedaPageOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaPageOptionsTextResponseParams = TypedDict('SportskeedaPageOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaPageOptionsStreamParams = TypedDict('SportskeedaPageOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaPlayerStatsDefaultParams = TypedDict('SportskeedaPlayerStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'event_type': NotRequired[Literal['0', '1', '2', '3']],
}, total=False)

SportskeedaPlayerStatsTextResponseParams = TypedDict('SportskeedaPlayerStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'event_type': NotRequired[Literal['0', '1', '2', '3']],
}, total=False)

SportskeedaPlayerStatsStreamParams = TypedDict('SportskeedaPlayerStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'event_type': NotRequired[Literal['0', '1', '2', '3']],
}, total=False)

SportskeedaProfileDefaultParams = TypedDict('SportskeedaProfileDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaProfileTextResponseParams = TypedDict('SportskeedaProfileTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaProfileStreamParams = TypedDict('SportskeedaProfileStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaQuizDefaultParams = TypedDict('SportskeedaQuizDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaQuizTextResponseParams = TypedDict('SportskeedaQuizTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaQuizStreamParams = TypedDict('SportskeedaQuizStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaQuizCategoriesDefaultParams = TypedDict('SportskeedaQuizCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SportskeedaQuizCategoriesTextResponseParams = TypedDict('SportskeedaQuizCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SportskeedaQuizCategoriesStreamParams = TypedDict('SportskeedaQuizCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SportskeedaQuizzesDefaultParams = TypedDict('SportskeedaQuizzesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[Literal['anime/quiz', 'cricket/quiz', 'daily-soaps/quiz', 'esports/quiz', 'fortnite/quiz', 'minecraft/quiz', 'movies/quiz', 'pokemon/quiz', 'shows/quiz', 'tennis/quiz', 'wwe/quiz']],
}, total=False)

SportskeedaQuizzesTextResponseParams = TypedDict('SportskeedaQuizzesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[Literal['anime/quiz', 'cricket/quiz', 'daily-soaps/quiz', 'esports/quiz', 'fortnite/quiz', 'minecraft/quiz', 'movies/quiz', 'pokemon/quiz', 'shows/quiz', 'tennis/quiz', 'wwe/quiz']],
}, total=False)

SportskeedaQuizzesStreamParams = TypedDict('SportskeedaQuizzesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[Literal['anime/quiz', 'cricket/quiz', 'daily-soaps/quiz', 'esports/quiz', 'fortnite/quiz', 'minecraft/quiz', 'movies/quiz', 'pokemon/quiz', 'shows/quiz', 'tennis/quiz', 'wwe/quiz']],
}, total=False)

SportskeedaSalaryCapDefaultParams = TypedDict('SportskeedaSalaryCapDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'q': NotRequired[str],
    'sort_by': NotRequired[Literal['player', 'cap_number', 'cut_pre_june_1_dead_money', 'cut_pre_june_1_cap_saving', 'cut_post_june_1_dead_money', 'cut_post_june_1_cap_saving', 'trade_pre_june_1_dead_money', 'trade_pre_june_1_cap_saving', 'trade_post_june_1_dead_money', 'trade_post_june_1_cap_saving', 'restructure_cap_saving', 'extension_cap_saving']],
    'order': NotRequired[Literal['asc', 'desc']],
}, total=False)

SportskeedaSalaryCapTextResponseParams = TypedDict('SportskeedaSalaryCapTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'q': NotRequired[str],
    'sort_by': NotRequired[Literal['player', 'cap_number', 'cut_pre_june_1_dead_money', 'cut_pre_june_1_cap_saving', 'cut_post_june_1_dead_money', 'cut_post_june_1_cap_saving', 'trade_pre_june_1_dead_money', 'trade_pre_june_1_cap_saving', 'trade_post_june_1_dead_money', 'trade_post_june_1_cap_saving', 'restructure_cap_saving', 'extension_cap_saving']],
    'order': NotRequired[Literal['asc', 'desc']],
}, total=False)

SportskeedaSalaryCapStreamParams = TypedDict('SportskeedaSalaryCapStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'q': NotRequired[str],
    'sort_by': NotRequired[Literal['player', 'cap_number', 'cut_pre_june_1_dead_money', 'cut_pre_june_1_cap_saving', 'cut_post_june_1_dead_money', 'cut_post_june_1_cap_saving', 'trade_pre_june_1_dead_money', 'trade_pre_june_1_cap_saving', 'trade_post_june_1_dead_money', 'trade_post_june_1_cap_saving', 'restructure_cap_saving', 'extension_cap_saving']],
    'order': NotRequired[Literal['asc', 'desc']],
}, total=False)

SportskeedaScheduleDefaultParams = TypedDict('SportskeedaScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaScheduleTextResponseParams = TypedDict('SportskeedaScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaScheduleStreamParams = TypedDict('SportskeedaScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaSectionsDefaultParams = TypedDict('SportskeedaSectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SportskeedaSectionsTextResponseParams = TypedDict('SportskeedaSectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SportskeedaSectionsStreamParams = TypedDict('SportskeedaSectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SportskeedaSitemapItemsDefaultParams = TypedDict('SportskeedaSitemapItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': NotRequired[str],
    'sitemap_url': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaSitemapItemsTextResponseParams = TypedDict('SportskeedaSitemapItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': NotRequired[str],
    'sitemap_url': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaSitemapItemsStreamParams = TypedDict('SportskeedaSitemapItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': NotRequired[str],
    'sitemap_url': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaSitemapsDefaultParams = TypedDict('SportskeedaSitemapsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SportskeedaSitemapsTextResponseParams = TypedDict('SportskeedaSitemapsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SportskeedaSitemapsStreamParams = TypedDict('SportskeedaSitemapsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SportskeedaStandingsDefaultParams = TypedDict('SportskeedaStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'season': NotRequired[Literal[2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013]],
}, total=False)

SportskeedaStandingsTextResponseParams = TypedDict('SportskeedaStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'season': NotRequired[Literal[2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013]],
}, total=False)

SportskeedaStandingsStreamParams = TypedDict('SportskeedaStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'season': NotRequired[Literal[2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013]],
}, total=False)

SportskeedaStandingsOptionsDefaultParams = TypedDict('SportskeedaStandingsOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'season': NotRequired[Literal[2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013]],
}, total=False)

SportskeedaStandingsOptionsTextResponseParams = TypedDict('SportskeedaStandingsOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'season': NotRequired[Literal[2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013]],
}, total=False)

SportskeedaStandingsOptionsStreamParams = TypedDict('SportskeedaStandingsOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'season': NotRequired[Literal[2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013]],
}, total=False)

SportskeedaTaxonomySearchDefaultParams = TypedDict('SportskeedaTaxonomySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

SportskeedaTaxonomySearchTextResponseParams = TypedDict('SportskeedaTaxonomySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

SportskeedaTaxonomySearchStreamParams = TypedDict('SportskeedaTaxonomySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

SportskeedaTopicDefaultParams = TypedDict('SportskeedaTopicDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaTopicTextResponseParams = TypedDict('SportskeedaTopicTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaTopicStreamParams = TypedDict('SportskeedaTopicStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaTradeValuesDefaultParams = TypedDict('SportskeedaTradeValuesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[Literal['nfl/fantasy-football-trade-value-charts', 'nfl/dynasty-trade-value-charts']],
    'position': NotRequired[Literal['All', 'QB', 'RB', 'WR', 'TE']],
    'scoring': NotRequired[Literal['ppr', 'non_ppr', '0.5_ppr']],
    'superflex': NotRequired[bool],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaTradeValuesTextResponseParams = TypedDict('SportskeedaTradeValuesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[Literal['nfl/fantasy-football-trade-value-charts', 'nfl/dynasty-trade-value-charts']],
    'position': NotRequired[Literal['All', 'QB', 'RB', 'WR', 'TE']],
    'scoring': NotRequired[Literal['ppr', 'non_ppr', '0.5_ppr']],
    'superflex': NotRequired[bool],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaTradeValuesStreamParams = TypedDict('SportskeedaTradeValuesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[Literal['nfl/fantasy-football-trade-value-charts', 'nfl/dynasty-trade-value-charts']],
    'position': NotRequired[Literal['All', 'QB', 'RB', 'WR', 'TE']],
    'scoring': NotRequired[Literal['ppr', 'non_ppr', '0.5_ppr']],
    'superflex': NotRequired[bool],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SportskeedaTransactionsDefaultParams = TypedDict('SportskeedaTransactionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': NotRequired[str],
    'season': NotRequired[Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026]],
    'month': Required[Literal['022020', '032020', '042020', '052020', '062020', '072020', '082020', '092020', '102020', '112020', '122020', '012021', '022021', '032021', '042021', '052021', '062021', '072021', '082021', '092021', '102021', '112021', '122021', '012022', '022022', '032022', '042022', '052022', '062022', '072022', '082022', '092022', '102022', '112022', '122022', '012023', '022023', '032023', '042023', '052023', '062023', '072023', '082023', '092023', '102023', '112023', '122023', '012024', '022024', '032024', '042024', '052024', '062024', '072024', '082024', '092024', '102024', '112024', '122024', '012025', '022025', '032025', '042025', '052025', '062025', '072025', '082025', '092025', '102025', '112025', '122025', '012026', '022026', '032026', '042026', '052026', '062026', '072026', '082026', '092026']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SportskeedaTransactionsTextResponseParams = TypedDict('SportskeedaTransactionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': NotRequired[str],
    'season': NotRequired[Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026]],
    'month': Required[Literal['022020', '032020', '042020', '052020', '062020', '072020', '082020', '092020', '102020', '112020', '122020', '012021', '022021', '032021', '042021', '052021', '062021', '072021', '082021', '092021', '102021', '112021', '122021', '012022', '022022', '032022', '042022', '052022', '062022', '072022', '082022', '092022', '102022', '112022', '122022', '012023', '022023', '032023', '042023', '052023', '062023', '072023', '082023', '092023', '102023', '112023', '122023', '012024', '022024', '032024', '042024', '052024', '062024', '072024', '082024', '092024', '102024', '112024', '122024', '012025', '022025', '032025', '042025', '052025', '062025', '072025', '082025', '092025', '102025', '112025', '122025', '012026', '022026', '032026', '042026', '052026', '062026', '072026', '082026', '092026']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SportskeedaTransactionsStreamParams = TypedDict('SportskeedaTransactionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': NotRequired[str],
    'season': NotRequired[Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026]],
    'month': Required[Literal['022020', '032020', '042020', '052020', '062020', '072020', '082020', '092020', '102020', '112020', '122020', '012021', '022021', '032021', '042021', '052021', '062021', '072021', '082021', '092021', '102021', '112021', '122021', '012022', '022022', '032022', '042022', '052022', '062022', '072022', '082022', '092022', '102022', '112022', '122022', '012023', '022023', '032023', '042023', '052023', '062023', '072023', '082023', '092023', '102023', '112023', '122023', '012024', '022024', '032024', '042024', '052024', '062024', '072024', '082024', '092024', '102024', '112024', '122024', '012025', '022025', '032025', '042025', '052025', '062025', '072025', '082025', '092025', '102025', '112025', '122025', '012026', '022026', '032026', '042026', '052026', '062026', '072026', '082026', '092026']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SportskeedaTransactionsOptionsDefaultParams = TypedDict('SportskeedaTransactionsOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026]],
}, total=False)

SportskeedaTransactionsOptionsTextResponseParams = TypedDict('SportskeedaTransactionsOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026]],
}, total=False)

SportskeedaTransactionsOptionsStreamParams = TypedDict('SportskeedaTransactionsOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026]],
}, total=False)

SportskeedaVideoDefaultParams = TypedDict('SportskeedaVideoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaVideoTextResponseParams = TypedDict('SportskeedaVideoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaVideoStreamParams = TypedDict('SportskeedaVideoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaVideosDefaultParams = TypedDict('SportskeedaVideosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': NotRequired[str],
}, total=False)

SportskeedaVideosTextResponseParams = TypedDict('SportskeedaVideosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': NotRequired[str],
}, total=False)

SportskeedaVideosStreamParams = TypedDict('SportskeedaVideosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': NotRequired[str],
}, total=False)

SportskeedaWikiActivityDefaultParams = TypedDict('SportskeedaWikiActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'sort_by': NotRequired[Literal['author_name', 'updated_at']],
}, total=False)

SportskeedaWikiActivityTextResponseParams = TypedDict('SportskeedaWikiActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'sort_by': NotRequired[Literal['author_name', 'updated_at']],
}, total=False)

SportskeedaWikiActivityStreamParams = TypedDict('SportskeedaWikiActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'sort_by': NotRequired[Literal['author_name', 'updated_at']],
}, total=False)

SportskeedaWikiArticleDefaultParams = TypedDict('SportskeedaWikiArticleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaWikiArticleTextResponseParams = TypedDict('SportskeedaWikiArticleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaWikiArticleStreamParams = TypedDict('SportskeedaWikiArticleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

SportskeedaWikiCategoriesDefaultParams = TypedDict('SportskeedaWikiCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'wiki': Required[Literal['minecraft', 'terraria', 'naruto', 'tiktok', 'youtube', 'gta', 'one-piece', 'sk-communities']],
}, total=False)

SportskeedaWikiCategoriesTextResponseParams = TypedDict('SportskeedaWikiCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'wiki': Required[Literal['minecraft', 'terraria', 'naruto', 'tiktok', 'youtube', 'gta', 'one-piece', 'sk-communities']],
}, total=False)

SportskeedaWikiCategoriesStreamParams = TypedDict('SportskeedaWikiCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'wiki': Required[Literal['minecraft', 'terraria', 'naruto', 'tiktok', 'youtube', 'gta', 'one-piece', 'sk-communities']],
}, total=False)

SportskeedaWikiContributorsDefaultParams = TypedDict('SportskeedaWikiContributorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'sort_by': NotRequired[Literal['author_name', 'contributions', 'updated_at']],
}, total=False)

SportskeedaWikiContributorsTextResponseParams = TypedDict('SportskeedaWikiContributorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'sort_by': NotRequired[Literal['author_name', 'contributions', 'updated_at']],
}, total=False)

SportskeedaWikiContributorsStreamParams = TypedDict('SportskeedaWikiContributorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'sort_by': NotRequired[Literal['author_name', 'contributions', 'updated_at']],
}, total=False)

SportskeedaWikiIssuesDefaultParams = TypedDict('SportskeedaWikiIssuesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'status': NotRequired[Literal['opened', 'closed']],
}, total=False)

SportskeedaWikiIssuesTextResponseParams = TypedDict('SportskeedaWikiIssuesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'status': NotRequired[Literal['opened', 'closed']],
}, total=False)

SportskeedaWikiIssuesStreamParams = TypedDict('SportskeedaWikiIssuesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'status': NotRequired[Literal['opened', 'closed']],
}, total=False)

SportskeedaWikiOptionsDefaultParams = TypedDict('SportskeedaWikiOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SportskeedaWikiOptionsTextResponseParams = TypedDict('SportskeedaWikiOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SportskeedaWikiOptionsStreamParams = TypedDict('SportskeedaWikiOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SportskeedaWikiPagesDefaultParams = TypedDict('SportskeedaWikiPagesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'wiki': Required[Literal['minecraft', 'terraria', 'naruto', 'tiktok', 'youtube', 'gta', 'one-piece', 'sk-communities']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['ASC', 'DESC']],
    'sort_by': NotRequired[Literal['last_updated', 'page_size', 'ratings', 'issues_count']],
    'search': NotRequired[str],
}, total=False)

SportskeedaWikiPagesTextResponseParams = TypedDict('SportskeedaWikiPagesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'wiki': Required[Literal['minecraft', 'terraria', 'naruto', 'tiktok', 'youtube', 'gta', 'one-piece', 'sk-communities']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['ASC', 'DESC']],
    'sort_by': NotRequired[Literal['last_updated', 'page_size', 'ratings', 'issues_count']],
    'search': NotRequired[str],
}, total=False)

SportskeedaWikiPagesStreamParams = TypedDict('SportskeedaWikiPagesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'wiki': Required[Literal['minecraft', 'terraria', 'naruto', 'tiktok', 'youtube', 'gta', 'one-piece', 'sk-communities']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['ASC', 'DESC']],
    'sort_by': NotRequired[Literal['last_updated', 'page_size', 'ratings', 'issues_count']],
    'search': NotRequired[str],
}, total=False)

SportskeedaWikiSummaryDefaultParams = TypedDict('SportskeedaWikiSummaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

SportskeedaWikiSummaryTextResponseParams = TypedDict('SportskeedaWikiSummaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

SportskeedaWikiSummaryStreamParams = TypedDict('SportskeedaWikiSummaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)
