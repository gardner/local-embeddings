import click
from google import genai

# Get an API key from https://aistudio.google.com/apikey
client = genai.Client(api_key="AIXXXXXXXX")


@click.command()
@click.argument("contents")
def main(contents):
    result = client.models.embed_content(
            model="gemini-embedding-001",
            contents=contents)

    print(result.embeddings)

if __name__ == "__main__":
    main()
