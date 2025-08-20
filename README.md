# 🚀 Web Scraping Backend

A simple and respectful web scraping API that fetches the latest headlines from Hacker News.

## What it does

This backend app scrapes the top 10 headlines from [Hacker News](https://news.ycombinator.com/) and serves them through a clean REST API. It's built with Python and Flask, and it's designed to be respectful of website policies.

## ✨ Features

- **Respectful scraping**: Checks robots.txt before scraping (good web citizen!)
- **Clean API**: Simple GET endpoint to fetch headlines
- **CORS enabled**: Ready to work with frontend applications
- **Error handling**: Graceful fallbacks when things go wrong

## 🛠️ Tech Stack

- **Python** - 3.13.7
- **Flask** - Web framework
- **BeautifulSoup** - HTML parsing
- **Requests** - HTTP client
- **Flask-CORS** - Cross-origin support

## 🚀 Quick Start

1. **Install dependencies**
   ```bash
   pip install flask flask-cors requests beautifulsoup4
   ```

2. **Run the server**
   ```bash
   python server.py
   ```

3. **Access the API**
   ```
   GET http://127.0.0.1:8080/api/scrape
   ```

## 📡 API Endpoints

### GET `/api/scrape`
Fetches the latest 10 headlines from Hacker News.
