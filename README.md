# Bank Analysis Scraper

This Scrapy project scrapes bank information from `analizbankov.ru`.

## Spiders

### `bank_analysis_spider`

This spider crawls the website to extract various bank data points like norm breaches, indicators, and problematic banks.

#### How to run the spider

To run the spider, use the following command in the project's root directory:

```bash
scrapy crawl bank_analysis_spider -o output.jsonl
```

This command saves the scraped items to `output.jsonl`. Additionally, the spider's `closed` method processes and saves collected data into separate CSV files (`narush.csv`, `indicators.csv`, `problematic.csv`, `bank_details.csv`), assuming the commented-out code is activated.

### `bank_details_spider`

This spider focuses on extracting detailed information for each bank from a different starting point.

#### How to run the spider

To run the spider, use the following command in the project's root directory:

```bash
scrapy crawl bank_details_spider -o bank_details.jsonl
```

This will start the spider, and the scraped data containing detailed bank information will be saved in `bank_details.jsonl`.

## Data

The spiders scrape the following information:

*   **Categorized Bank Data**: The `bank_analysis_spider` scrapes data on norm breaches, financial indicators, and problematic banks. This data is yielded as items and can be saved to a file like `output.jsonl`.
*   **Bank Details**: Both spiders collect detailed information on individual banks.
    *   `bank_analysis_spider` collects details from various pages and saves them into `_bank_details.csv` upon closing.
    *   `bank_details_spider` is dedicated to scraping detailed bank profiles and saves them directly to its output file, e.g., `bank_details.jsonl`.

## Project Structure

*   `bank_analysis/spiders/bank_analysis_spider.py`: Contains the main spider logic.
*   `bank_analysis/settings.py`: Scrapy settings for the project. `AUTOTHROTTLE_ENABLED` is turned on to be respectful to the target website.
*   `bank_analysis/items.py`: Defines the data structure for the scraped items.
*   `bank_analysis/pipelines.py`: Can be used to process the scraped items.
*   `bank_analysis/middlewares.py`: Can be used to hook into Scrapy's request/response processing.

## Data Cleaning

The `cleaning.ipynb` notebook processes the raw JSONL data from the scraper and creates cleaned parquet files.

The following cleaning steps are performed:

*   **Bank Analysis Indicators (`bank_analysis_indicators_cleaned.parquet`)**:
    *   Reads from `bank_analysis_indicators.jsonl`.
    *   Removes rows with missing values.
    *   Extracts and formats the date.
    *   Deduplicates the data.

*   **CBR Norms Breached (`bank_norms_breached_cleaned.parquet`)**:
    *   Reads from `bank_analysis_tables_with_indicators.jsonl`.
    *   Filters for rows related to norm breaches.
    *   Extracts and formats the date.
    *   Deduplicates the data.

*   **Expert-Defined Problematic Banks (`bank_expert_problems_cleaned.parquet`)**:
    *   Reads from `bank_analysis_tables_with_indicators.jsonl`.
    *   Filters for rows with expert-defined problems.
    *   Extracts and formats the date.
    *   Deduplicates the data.

*   **Other Problems (`bank_norms_cleaned.parquet`)**:
    *   Reads from `bank_analysis_tables_with_indicators.jsonl`.
    *   Filters for other types of problems.
    *   Extracts and formats the date.
    *   Deduplicates the data.
