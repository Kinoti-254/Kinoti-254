import urllib.request
import json
import re
from datetime import datetime, timezone

def get_top_hn_stories(limit=5):
    url = "https://firebaseio.com"
    req = urllib.request.urlopen(url)
    story_ids = json.loads(req.read().decode("utf-8"))[:limit]
    
    stories = []
    for sid in story_ids:
        item_url = f"https://firebaseio.com{sid}.json"
        item_req = urllib.request.urlopen(item_url)
        item = json.loads(item_req.read().decode("utf-8"))
        title = item.get("title", "No Title")
        link = item.get("url", f"https://ycombinator.com{sid}")
        stories.append(f"- [{title}]({link})")
    return "\n".join(stories)

def update_readme():
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    news_section = get_top_hn_stories()
    replacement = f"<!-- DAILY_NEWS_START -->\n### 📰 Daily Top Tech Stories\n{news_section}\n\n*Updated: {now}*\n<!-- DAILY_NEWS_END -->"

    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    updated_readme = re.sub(
        r"<!-- DAILY_NEWS_START -->.*<!-- DAILY_NEWS_END -->",
        replacement,
        readme,
        flags=re.DOTALL
    )

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(updated_readme)

if __name__ == "__main__":
    update_readme()
