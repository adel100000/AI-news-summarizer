\# AI News Summarizer CLI



\[!\[Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)



An AI-powered command-line tool that summarizes news articles or any text input. Built using HuggingFace Transformers, this project demonstrates natural language processing, text cleaning, sentiment analysis, and terminal UX design.



\## Features

\- Summarizes news articles from URL or local file

\- Cleans and preprocesses text automatically

\- Optional sentiment analysis

\- Estimated reading time for summaries

\- Slick terminal output with colors and formatting



\## Installation



git clone <repo\_url>

cd ai-news-summarizer

python -m venv venv

venv\\Scripts\\activate  # Windows

pip install -r requirements.txt



\## Usage



python summarizer.py --url "https://example.com/article" --verbose --sentiment

python summarizer.py --file sample\_articles/sample1.txt





\## Example



> python summarizer.py --file sample\_articles/sample1.txt

Summary: ...

Estimated Reading Time: 1.5 min

Sentiment: Positive





\#Technical details



Model: facebook/bart-large-cnn (state-of-the-art summarization)



Preprocessing: regex-based text cleaning



Sentiment: TextBlob polarity



Terminal: Rich library for enhanced UX





\## Extra Notes



This project was made in part as a demonstration of the knowledge I gained from the IBMSkillsBuild course "AI Literacy" and as a byproduct of my interest in Artificial Intelligence and Machine Learning engineering.

