import json
import urllib.error
import urllib.request

url = "https://jsonplaceholder.typicode.com/posts/1"
try:
    with urllib.request.urlopen(url, timeout=10) as response:
        print("Statuscode:", response.status)

        inhoud = response.read().decode("utf-8")
        gegevens = json.loads(inhoud)

        print("Titel:", gegevens["title"])
        print("Bericht:", gegevens["body"])

except urllib.error.HTTPError as fout:
    print("HTTP-fout:", fout.code)

except TimeoutError:
    print("Het verzoek duurde te lang.")

except urllib.error.URLError as fout:
    print("Verbindingsfout:", fout.reason)
