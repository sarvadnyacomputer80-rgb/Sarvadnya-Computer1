import gspread
from google.oauth2.service_account import Credentials
import os
import time
from services.logger import setup_logger

logger = setup_logger(__name__)

class SheetsClient:
    def __init__(self):
        self.spreadsheet_id = os.getenv('GOOGLE_SHEETS_ID')
        self.credentials = self._get_credentials()
        self.client = None
        self.sheet = None
        self.products_cache = []
        self.cache_time = 0
        self.cache_ttl = 300  # Refresh cache every 5 minutes
        
        if self.credentials:
            try:
                self.client = gspread.authorize(self.credentials)
                self.sheet = self.client.open_by_key(self.spreadsheet_id)
            except Exception as e:
                logger.error(f"Failed to initialize SheetsClient: {e}")

    def _get_credentials(self):
        scopes = [
            'https://www.googleapis.com/auth/spreadsheets.readonly',
            'https://www.googleapis.com/auth/drive.readonly'
        ]

        # Try JSON key file first, then env vars
        key_file = os.getenv('GOOGLE_SERVICE_ACCOUNT_JSON')
        if key_file and os.path.exists(key_file):
            return Credentials.from_service_account_file(key_file, scopes=scopes)

        # Build credentials from env vars
        private_key = os.getenv('GOOGLE_PRIVATE_KEY', '').replace('\\n', '\n')
        if not private_key:
            logger.warning("Google credentials not fully provided")
            return None

        cred_dict = {
            "type": "service_account",
            "project_id": os.getenv('GOOGLE_PROJECT_ID', ''),
            "private_key_id": os.getenv('GOOGLE_PRIVATE_KEY_ID', ''),
            "private_key": private_key,
            "client_email": os.getenv('GOOGLE_SERVICE_ACCOUNT_EMAIL', ''),
            "client_id": os.getenv('GOOGLE_CLIENT_ID', ''),
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
        }
        return Credentials.from_service_account_info(cred_dict, scopes=scopes)

    def _refresh_cache(self):
        now = time.time()
        if now - self.cache_time < self.cache_ttl and self.products_cache:
            return

        if not self.sheet:
            logger.error("No active sheet connection")
            return

        try:
            worksheet = self.sheet.worksheet('Products')
            records = worksheet.get_all_records()
            self.products_cache = []

            for row in records:
                if not row.get('name'):
                    continue
                product = {
                    'name': str(row.get('name', '')).strip(),
                    'brand': str(row.get('brand', '')).strip(),
                    'category': str(row.get('category', '')).strip(),
                    'sub_category': str(row.get('sub_category', '')).strip(),
                    'price': self._parse_number(row.get('price', 0)),
                    'mrp': self._parse_number(row.get('mrp', 0)),
                    'processor': str(row.get('processor', '')).strip(),
                    'ram': str(row.get('ram', '')).strip(),
                    'storage': str(row.get('storage', '')).strip(),
                    'display_size': str(row.get('display_size', '')).strip(),
                    'graphics': str(row.get('graphics', '')).strip(),
                    'battery': str(row.get('battery', '')).strip(),
                    'condition': str(row.get('condition', 'new')).strip().lower(),
                    'warranty': str(row.get('warranty', '')).strip(),
                    'in_stock': str(row.get('in_stock', 'TRUE')).strip().upper() == 'TRUE',
                    'quantity': self._parse_number(row.get('quantity', 0)),
                    'description': str(row.get('description', '')).strip(),
                    'shipping_fee': self._parse_number(row.get('shipping_fee', 999)),
                    'featured': str(row.get('featured', 'FALSE')).strip().upper() == 'TRUE',
                    'slug': str(row.get('slug', '')).strip(),
                    'image_url': str(row.get('image_url', '')).strip(),
                }
                self.products_cache.append(product)

            self.cache_time = now
            logger.info(f"Products cache refreshed: {len(self.products_cache)} products")

        except Exception as e:
            logger.error(f"Failed to refresh products cache: {e}")
            # Keep old cache if refresh fails

    def _parse_number(self, value):
        try:
            cleaned = str(value).replace(',', '').replace('₹', '').replace(' ', '').strip()
            return float(cleaned) if '.' in cleaned else int(cleaned)
        except:
            return 0

    def search_products(self, brand=None, category=None, max_price=None, min_price=None, search_text=None, condition=None, limit=10):
        self._refresh_cache()
        results = self.products_cache.copy()

        # Filter: in_stock only
        results = [p for p in results if p['in_stock']]

        # Filter: brand
        if brand:
            brand_lower = brand.lower()
            results = [p for p in results if brand_lower in p['brand'].lower()]

        # Filter: category
        if category:
            cat_lower = category.lower()
            if cat_lower == 'refurbished':
                results = [p for p in results if p['condition'] == 'refurbished']
            elif cat_lower == 'new':
                results = [p for p in results if p['condition'] == 'new']
            elif cat_lower in ['gaming', 'workstation', 'accessory', 'accessories']:
                results = [p for p in results if cat_lower in p['category'].lower() or cat_lower in p['sub_category'].lower() or cat_lower in p['name'].lower()]
            else:
                results = [p for p in results if cat_lower in p['category'].lower()]

        # Filter: condition
        if condition:
            results = [p for p in results if p['condition'] == condition.lower()]

        # Filter: price range
        if max_price:
            results = [p for p in results if p['price'] <= max_price]
        if min_price:
            results = [p for p in results if p['price'] >= min_price]

        # Filter: search text
        if search_text:
            search_lower = search_text.lower()
            results = [p for p in results if
                search_lower in p['name'].lower() or
                search_lower in p['brand'].lower() or
                search_lower in p['processor'].lower() or
                search_lower in p['category'].lower() or
                search_lower in p['ram'].lower() or
                search_lower in p['storage'].lower()
            ]

        # Sort: featured first, then by price
        results.sort(key=lambda x: (not x['featured'], x['price']))

        return results[:limit]

    def get_all_brands(self):
        self._refresh_cache()
        brands = list(set(p['brand'] for p in self.products_cache if p['brand'] and p['in_stock']))
        return sorted(brands)

    def get_all_categories(self):
        self._refresh_cache()
        categories = list(set(p['category'] for p in self.products_cache if p['category'] and p['in_stock']))
        return sorted(categories)

    def get_product_count(self):
        self._refresh_cache()
        return len([p for p in self.products_cache if p['in_stock']])
