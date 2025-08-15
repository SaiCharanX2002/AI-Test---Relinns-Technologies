"""
Relinns Technologies Assessment
--------------------------------
Task: Create a console-based chatbot using ChatGPT API that answers using the content from a given website.

Author: Bola Sai Charan
Language: Python
"""

# ------------------ Step 1: Import required libraries ------------------
import os
import requests
from bs4 import BeautifulSoup
from openai import OpenAI

# ------------------ Step 2: Environment setup ------------------
"""
1. Install the required libraries before running:
   pip install openai requests beautifulsoup4

2. Get your OpenAI API key from https://platform.openai.com
3. Set the API key as an environment variable:
   Linux/Mac:
       export OPENAI_API_KEY="your_api_key_here"
   Windows PowerShell:
       setx OPENAI_API_KEY "your_api_key_here"
"""

# Initialize OpenAI API client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ------------------ Step 3: Web scraping function ------------------
def scrape_website(url):
    """
    Fetch and clean website content.
    Args:
        url (str): Website URL to scrape
    Returns:
        str: Cleaned text content from the website
    """
    print(f"[INFO] Scraping content from {url} ...")
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Could not fetch the website: {e}")
        return ""

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove script and style elements
    for element in soup(["script", "style"]):
        element.decompose()

    # Extract visible text
    text = " ".join(soup.stripped_strings)
    print("[INFO] Website content scraped successfully!")
    return text

# ------------------ Step 4: Load website data ------------------
website_url = "https://www.f5.com/go/product/welcome-to-nginx"
website_content = scrape_website(website_url)

if not website_content:
    print("[ERROR] No content scraped. Exiting...")
    exit()

# ------------------ Step 5: Chatbot function ------------------
def chatbot_response(user_input):
    """
    Generate chatbot response using ChatGPT API.
    Args:
        user_input (str): Question from the user
    Returns:
        str: Chatbot's answer based on website content
    """
    prompt = f"""You are a chatbot that only answers using the following website content:
    {website_content}
    Question: {user_input}
    Answer:"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Uses OpenAI's fast and affordable GPT model
            messages=[
                {"role": "system", "content": "You are a helpful assistant that answers strictly from provided content."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"[ERROR] API request failed: {e}"

# ------------------ Step 6: Console chatbot loop ------------------
if __name__ == "__main__":
    print("\n=== Console Chatbot: NGINX Info Assistant ===")
    print("Type your question about the website content.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Bot: Goodbye!")
            break
        answer = chatbot_response(user_input)
        print("Bot:", answer)

"""
-------------------- Step-by-Step Process Documentation --------------------

1. Environment Setup:
   - Installed dependencies: openai, requests, beautifulsoup4
   - Created OpenAI API key and set it as environment variable

2. Extracting Website Data:
   - Used requests to fetch HTML from https://www.f5.com/go/product/welcome-to-nginx
   - Used BeautifulSoup to parse HTML and remove unwanted tags
   - Extracted visible text into 'website_content' variable

3. Processing Data:
   - Cleaned text to remove extra spaces and irrelevant sections
   - Stored it for ChatGPT context

4. Implementing Chatbot:
   - Function 'chatbot_response' sends both user query and scraped text to ChatGPT API
   - Configured ChatGPT to answer strictly from provided content

5. Console Demonstration:
   - While loop allows interactive Q&A in the terminal
   - User types question, gets answer
   - Typing 'exit' ends the session
"""
