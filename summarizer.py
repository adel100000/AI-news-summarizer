
# summarizer.py
import argparse
import requests
from bs4 import BeautifulSoup
from transformers import pipeline
from utils import clean_text, estimate_reading_time, sentiment_analysis
from rich.console import Console

console = Console()

def get_text_from_url(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "lxml")
        paragraphs = soup.find_all('p')
        return "\n".join([p.get_text() for p in paragraphs])
    except Exception as e:
        console.print(f"[red]Error fetching URL:[/red] {e}")
        return ""

def get_text_from_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        console.print(f"[red]Error reading file:[/red] {e}")
        return ""

def main():
    parser = argparse.ArgumentParser(description="AI News Summarizer CLI")
    parser.add_argument("--url", type=str, help="URL of the article to summarize")
    parser.add_argument("--file", type=str, help="Path to local text file")
    parser.add_argument("--verbose", action="store_true", help="Show original and cleaned text")
    parser.add_argument("--sentiment", action="store_true", help="Show sentiment of the summary")
    args = parser.parse_args()

    if args.url:
        text = get_text_from_url(args.url)
    elif args.file:
        text = get_text_from_file(args.file)
    else:
        console.print("[red]Please provide a URL or file path[/red]")
        return

    cleaned_text = clean_text(text)
    if args.verbose:
        console.print("[bold yellow]Original Text:[/bold yellow]")
        console.print(text[:500] + "...\n")
        console.print("[bold green]Cleaned Text:[/bold green]")
        console.print(cleaned_text[:500] + "...\n")

    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    summary = summarizer(cleaned_text, max_length=150, min_length=40, do_sample=False)[0]['summary_text']

    console.print("[bold blue]Summary:[/bold blue]")
    console.print(summary)
    console.print(f"[cyan]Estimated Reading Time: {estimate_reading_time(summary)} min[/cyan]")

    if args.sentiment:
        sentiment = sentiment_analysis(summary)
        console.print(f"[magenta]Sentiment:[/magenta] {sentiment}")

if __name__ == "__main__":
    main()
