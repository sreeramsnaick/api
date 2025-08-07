import requests
url = "https://api.adviceslip.com/advice"
response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    advice = data['slip']['advice']
    print("✨ Need a boost? Here's a motivational thought for you:\n")
    print(f"💡 \"{advice}\"\n")
else:
    print("⚠️ Oops! Couldn't fetch your motivation. Try again later.")
