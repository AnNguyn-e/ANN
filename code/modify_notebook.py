import json
import re

notebook_path = 'd:/CODE_TEST/Python/ANN/Data_science_group/code/crawl.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        
        # We need to make modifications to the source
        # 1. Fix the prod_url and extract product_id
        # 2. Add original_price and discount_percent properly (if not perfectly done yet)
        # 3. Add reviews extraction using requests
        
        # New block replacing the single broken prod_url line:
        old_part = """                data = {}
                prod_url = f"https://tiki.vn/api/v2/products/{product_id}
                try:"""
                
        new_part = """                data = {}
                
                # Extract product_id from link
                product_id_match = re.search(r'-p(\\d+)\\.html', link)
                product_id = product_id_match.group(1) if product_id_match else "0"
                
                try:"""
        
        if old_part in source:
            source = source.replace(old_part, new_part)
            
        # Add original_price finding right after price
        price_part = """                try:
                    data["price"] = driver.find_element(By.CSS_SELECTOR, ".product-price__current-price").text
                except NoSuchElementException:
                    print("⊗ Skip: không có price", flush=True)
                    continue
                    
                try:
                    data["discount_percent"] = driver.find_element(By.CSS_SELECTOR, ".product-price__discount-rate").text
                except NoSuchElementException:
                    data["discount_percent"] = "N/A\"\"\""""

        # wait, the original source uses specific formatting. Let's just rewrite the whole data extraction part inside the for link loop.
        pass

# Since regex/replace might be tricky, let's just write the whole code cell string manually.
