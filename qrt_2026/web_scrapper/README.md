# web_scrapper (Scrapy)

Minimal instructions to set up and run the existing Scrapy project and spider.

## Prerequisites
- Python 3.8+ (or compatible)
- virtualenv or venv

## Setup
From the workspace root run:

```bash
cd qrt/web_scrapper
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
# install from the repo requirements (one level up)
pip install -r ../requirements.txt
# or install Scrapy directly
pip install scrapy
```

## Run the spider
Make sure you run commands from the project root `qrt/web_scrapper` (where `scrapy.cfg` lives).

```bash
cd qrt/web_scraper
scrapy crawl example

# Save output
scrapy crawl example -o output.json

# Run as a module (same effect)
python -m scrapy crawl example -o output.json

# Increase logging verbosity
scrapy crawl example -L DEBUG
```

## Files of interest
- Spider: [qrt/web_scrapper/web_scrapper/spiders/example.py](qrt/web_scrapper/web_scrapper/spiders/example.py)
- Project config: [qrt/web_scrapper/scrapy.cfg](qrt/web_scrapper/scrapy.cfg)
- Repo requirements: [qrt/requirements.txt](qrt/requirements.txt)

## Troubleshooting
- If you see `Exit Code: 2` when running `scrapy crawl example`, ensure you are in the project root (`qrt/web_scrapper`) and that `scrapy.cfg` is present.
- Activate the virtualenv before running commands so the `scrapy` executable refers to the installed package.

## Next steps
- Edit or add spiders under `qrt/web_scrapper/web_scrapper/spiders/`.
- Use `-o` to export results to CSV/JSON/NDJSON.

If you'd like, I can run the spider now and capture sample output.
