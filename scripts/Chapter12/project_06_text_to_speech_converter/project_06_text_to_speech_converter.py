"""A text-to-speech converter based on a local file or a web article"""

from newspaper import Article
from gtts import gTTS

def text_from_file(file_path):
    """
    Read and return the content of a local text file.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read().strip()

def text_from_url(url):
    """
    Extract and return the main text of an online article.
    """
    article = Article(url)
    article.download()
    article.parse()
    return article.text.strip()

def convert_text_to_speech(text, output_filename):
    """
    Convert the given text into speech and save the result as an MP3 file.
    """
    speech = gTTS(text=text, lang="en", slow=False)
    speech.save(output_filename)
    print(f"MP3 file created: {output_filename}")

def choose_text_source():
    """
    Ask the user to choose the source of the text.
    Repeat the request until a valid choice is entered.
    """
    while True:
        choice = input(
            "Enter 'file' for a local file or 'url' for a web article: "
        ).strip().lower()

        if choice in {"file", "url"}:
            return choice

        print("Invalid choice. Please enter 'file' or 'url'.")

def main():
    """
    Ask the user for a text source, extract the text,
    and convert it into an MP3 file.
    """
    print("Text to Speech Converter")
    print("Choose the source of the text.")

    try:
        choice = choose_text_source()

        if choice == "file":
            file_path = input("Enter the path to the text file: ").strip()
            text = text_from_file(file_path)
        else:
            url = input("Enter the URL of the article: ").strip()
            text = text_from_url(url)

        if not text:
            print("The extracted text is empty.")
            return

        output_filename = input(
            "Enter the name of the output MP3 file: "
        ).strip()

        if not output_filename:
            output_filename = "output.mp3"
        elif not output_filename.lower().endswith(".mp3"):
            output_filename += ".mp3"

        convert_text_to_speech(text, output_filename)

    except Exception as error:
        print("An error occurred during execution.")
        print(error)

if __name__ == "__main__":
    main()
