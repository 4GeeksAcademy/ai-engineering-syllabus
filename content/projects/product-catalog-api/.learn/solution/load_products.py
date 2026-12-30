"""Send the products of the suppliers to your API: uv run load_products.py.

The server has to be running in another terminal. It doesn't call the model.
"""

import json
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

URL = "http://127.0.0.1:8000/products"
PRODUCTS = Path(__file__).parent / "data" / "products.json"


def main() -> int:
    """Send each product with a POST, and show its id."""
    for product in json.loads(PRODUCTS.read_text(encoding="utf-8")):
        request = Request(
            URL,
            data=json.dumps(product).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=10) as response:
                saved = json.load(response)
        except HTTPError as error:
            print(f"{product['name']}: the API answers {error.code}")
            return 1
        except URLError:
            print("The API doesn't answer. Is the server running?")
            return 1
        print(f"{response.status} | id {saved['id']} | {saved['name']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
