from src.tools.tools import web_search
from src.tools.tools import scrape_url

# output = web_search("Latest news on AI research")
# print(output)

# results = scrape_url('https://en.wikipedia.org/wiki/Artificial_intelligence')
# print(results)

#tools now received @tool decorator so I must use invoke
r = web_search.invoke("What is the latest research on using AI for climate change mitigation?")
print(r)