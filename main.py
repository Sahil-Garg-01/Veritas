from crew import news_verification_crew
from datetime import datetime


def save_verdict_markdown(result):
    filename = f"verdict_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("# News Verification Report\n\n")
        f.write(str(result))
    return filename


def main():
    result = news_verification_crew.kickoff()
    markdown_file = save_verdict_markdown(result)
    return markdown_file


if __name__ == "__main__":
    main()
