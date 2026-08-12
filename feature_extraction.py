import re
from urllib.parse import urlparse
import tldextract

def extract_features(url):
    """
    Extracts features from a URL for phishing detection.
    """
    features = {}
    
    # 1. Length of URL
    features['url_length'] = len(url)
    
    # 2. Presence of IP address
    # IPv4 or IPv6 detection
    ipv4_pattern = re.compile(r'(([01]?\d\d?|2[0-4]\d|25[0-5])\.([01]?\d\d?|2[0-4]\d|25[0-5])\.([01]?\d\d?|2[0-4]\d|25[0-5])\.([01]?\d\d?|2[0-4]\d|25[0-5]))')
    ipv6_pattern = re.compile(r'([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}')
    features['has_ip'] = 1 if ipv4_pattern.search(url) or ipv6_pattern.search(url) else 0
    
    # 3. Number of dots
    features['num_dots'] = url.count('.')
    
    # 4. HTTPS usage
    parsed_url = urlparse(url)
    features['is_https'] = 1 if parsed_url.scheme == 'https' else 0
    
    # 5. Presence of "@" symbol
    features['has_at_symbol'] = 1 if '@' in url else 0
    
    # 6. Number of subdomains
    ext = tldextract.extract(url)
    subdomain = ext.subdomain
    # Count the number of subdomains by splitting on dot, filter out empty strings
    sub_parts = [part for part in subdomain.split('.') if part]
    features['num_subdomains'] = len(sub_parts)
    
    # 7. URL shortening service detection
    shortening_domains = [
        "bit.ly", "goo.gl", "shorte.st", "go2l.ink", "x.co", "ow.ly", "t.co", 
        "tinyurl.com", "tr.im", "is.gd", "cli.gs", "yfrog.com", "migre.me", 
        "ff.im", "tiny.cc", "url4.eu", "twit.ac", "su.pr", "twurl.nl", 
        "snipurl.com", "short.to", "budurl.com", "ping.fm", "post.ly", "just.as", 
        "bkite.com", "snipr.com", "fic.kr", "loopt.us", "doiop.com", "short.ie", 
        "kl.am", "wp.me", "rubyurl.com", "om.ly", "to.ly", "bit.do", "lnkd.in", 
        "db.tt", "qr.ae", "adf.ly", "bitly.com", "cur.lv", "ity.im", "q.gs", 
        "po.st", "bc.vc", "twitthis.com", "u.to", "j.mp", "buzurl.com", "cutt.us", 
        "u.bb", "yourls.org", "prettier.com", "scrnch.me", "filoops.info", 
        "vzturl.com", "qr.net", "1url.com", "tweez.me", "v.gd", "link.zip.net"
    ]
    domain_suffix = f"{ext.domain}.{ext.suffix}".lower()
    features['is_shortened'] = 1 if domain_suffix in shortening_domains or ext.domain.lower() == "tinyurl" else 0
    
    # 8. Presence of hyphen in domain
    features['has_hyphen'] = 1 if '-' in ext.domain else 0
    
    # 9. Digit count
    features['digit_count'] = sum(c.isdigit() for c in url)
    
    # 10. Special character count
    special_chars = ['?', '=', '&', '%', '#', '_', '~']
    features['special_char_count'] = sum(url.count(c) for c in special_chars)
    
    # 11. Suspicious keywords
    suspicious_keywords = ['login', 'verify', 'bank', 'secure', 'update', 'account', 'confirm', 'password', 'recover', 'signin', 'support', 'service', 'validation', 'auth', 'admin']
    features['has_suspicious_keyword'] = 1 if any(keyword in url.lower() for keyword in suspicious_keywords) else 0
    
    return features
