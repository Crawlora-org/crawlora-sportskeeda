import os

from crawlora_sportskeeda import SportskeedaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SportskeedaClient(api_key=api_key) as client:
    wiki_options = client.wiki_options()
    print('wiki_options', wiki_options)
    quiz_categories = client.quiz_categories()
    print('quiz_categories', quiz_categories)
