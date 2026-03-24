import re

def detect_intent(message):
    message_lower = message.lower().strip()
    
    # 1. Greeting
    greeting_patterns = [r'\bhi\b', r'\bhello\b', r'\bhey\b', r'\bnamaste\b', r'\bnamaskar\b', r'\bhelo\b', r'\bhiii\b']
    for p in greeting_patterns:
        if re.search(p, message_lower):
            # Only exact match greeting or very short messages
            if len(message_lower.split()) <= 3:
                return 'greeting'

    # 2. Menu
    menu_patterns = [r'\bmenu\b', r'\bhelp\b', r'^1$', r'^2$', r'^3$', r'^4$', r'^5$', r'^6$', r'^7$']
    for p in menu_patterns:
        if re.search(p, message_lower):
            if len(message_lower) < 6: # e.g. "menu", "1", "help"
                return 'menu'

    # 3. Branch Info
    branch_patterns = [r'\bbranch\b', r'\baddress\b', r'\blocation\b', r'\bcity\b', r'\bchalisgaon\b', r'\bnashik\b', r'\bjalgaon\b', r'\bshirpur\b', r'\bpune\b', r'\bpandharkawada\b', r'\bsambhajinagar\b', r'\bnandurbar\b']
    for p in branch_patterns:
        if re.search(p, message_lower):
            return 'branch_info'

    # 4. Finance / EMI
    finance_patterns = [r'\bemi\b', r'\bfinance\b', r'\bbajaj\b', r'\bidfc\b', r'\binstallment\b', r'\bloan\b', r'\bkist\b']
    for p in finance_patterns:
        if re.search(p, message_lower):
            return 'finance_emi'

    # 5. Service / Repair
    service_patterns = [r'\brepair\b', r'\bslow\b', r'\bupgrade\b', r'\bram\b', r'\bssd\b', r'\bvirus\b', r'\bscreen\b', r'\bformat\b', r'\bbattery\b', r'\breplace\b', r'\bbroken\b']
    for p in service_patterns:
        if re.search(p, message_lower):
            return 'service_repair'

    # 6. Order Help
    order_patterns = [r'\border\b', r'\bdelivery\b', r'\btracking\b', r'\bstatus\b', r'\btrack\b', r'\bdispatch\b']
    for p in order_patterns:
        if re.search(p, message_lower):
            return 'order_help'

    # 7. Policy Query
    policy_patterns = [r'\bpolicy\b', r'\breturn\b', r'\bwarranty\b', r'\brefund\b', r'\breplacement\b', r'\bshipping\b']
    for p in policy_patterns:
        if re.search(p, message_lower):
            # Ensure return is a policy context, not "return home"
            return 'policy_query'

    # 8. Escalate
    escalate_patterns = [r'\bcomplaint\b', r'\bproblem\b', r'\bhuman\b', r'\bmanager\b', r'\bcontact\b', r'\btalk to\b', r'\bcall\b', r'\bissue\b']
    for p in escalate_patterns:
        if re.search(p, message_lower):
            return 'escalate'

    # 9. Product Search (default if keywords match)
    product_patterns = [r'\blaptop\b', r'\bdell\b', r'\bhp\b', r'\blenovo\b', r'\bapple\b', r'\bsamsung\b', r'\basus\b', r'\bacer\b', r'\bmsi\b', r'\bprice\b', r'\bbudget\b', r'\bspecs\b', r'\bdesktop\b', r'\bmacbook\b']
    for p in product_patterns:
        if re.search(p, message_lower):
            return 'product_search'
            
    # Budget pattern specifically
    budget_patterns = [r'\b\d+k\b', r'\bunder\s*\d+\b', r'\b\d+\s*ke\s*andar\b', r'\bbudget\s*\d+\b']
    for p in budget_patterns:
        if re.search(p, message_lower):
            return 'product_search'

    # Any other thing, fallback to general
    return 'general'

def extract_entities(message):
    message_lower = message.lower()
    entities = {
        'brand': None,
        'category': None,
        'max_price': None,
        'search_text': message.strip()
    }
    
    # Extract Brand
    brands = ['dell', 'hp', 'lenovo', 'apple', 'macbook', 'samsung', 'asus', 'acer', 'msi']
    for b in brands:
        if re.search(r'\b' + b + r'\b', message_lower):
            entities['brand'] = b if b != 'macbook' else 'apple'
            break
            
    # Extract Category
    categories = ['laptop', 'gaming', 'refurbished', 'desktop', 'workstation', 'accessory', 'accessories']
    for c in categories:
        if re.search(r'\b' + c + r'\b', message_lower):
            entities['category'] = c
            break
            
    # Extract Budget
    # "30k", "under 30000", "30000 ke andar", "budget 25k"
    budget_match1 = re.search(r'\b(\d+)\s*k\b', message_lower)
    if budget_match1:
        entities['max_price'] = int(budget_match1.group(1)) * 1000
    
    budget_match2 = re.search(r'\bunder\s*(\d+)\b', message_lower)
    if budget_match2:
        val = int(budget_match2.group(1))
        entities['max_price'] = val * 1000 if val < 1000 else val

    budget_match3 = re.search(r'\b(\d+)\s*ke\s*andar\b', message_lower)
    if budget_match3:
        val = int(budget_match3.group(1))
        entities['max_price'] = val * 1000 if val < 1000 else val
        
    budget_match4 = re.search(r'\bbudget\s*(\d+)\b', message_lower)
    if budget_match4:
        val = int(budget_match4.group(1))
        entities['max_price'] = val * 1000 if val < 1000 else val
        
    return entities
