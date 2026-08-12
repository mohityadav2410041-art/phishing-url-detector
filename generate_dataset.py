import pandas as pd
import random
from feature_extraction import extract_features

legitimate_urls = [
    "https://www.google.com",
    "https://www.youtube.com",
    "https://www.facebook.com",
    "https://www.wikipedia.org",
    "https://www.amazon.com",
    "https://www.github.com",
    "https://www.microsoft.com",
    "https://www.apple.com",
    "https://www.linkedin.com",
    "https://www.netflix.com",
    "http://www.example.com",
    "https://python.org",
    "https://stackoverflow.com",
    "https://www.reddit.com",
    "https://www.yahoo.com",
    "https://www.bing.com",
    "https://www.instagram.com",
    "https://www.twitter.com",
    "https://www.quora.com",
    "https://www.nytimes.com",
    "https://www.bbc.com",
    "https://www.cnn.com",
    "https://www.weather.com",
    "https://www.nasa.gov",
    "https://www.craigslist.org",
    "https://www.spotify.com",
    "https://www.twitch.tv",
    "https://www.adobe.com",
    "https://www.dropbox.com",
    "https://www.wordpress.org",
    "https://www.ebay.com",
    "https://www.etsy.com",
    "https://www.pinterest.com",
    "https://www.tumblr.com",
    "https://www.vimeo.com",
    "https://www.dailymotion.com",
    "https://www.imdb.com",
    "https://www.hulu.com",
    "https://www.paypal.com",
    "https://www.chase.com",
    "https://www.bankofamerica.com",
    "https://www.wellsfargo.com",
    "https://www.citi.com",
    "https://www.capitalone.com",
    "https://www.americanexpress.com",
    "https://www.discover.com",
    "https://www.usbank.com",
    "https://www.pnc.com",
    "https://www.tdbank.com",
    "https://chatgpt.com/c/6a033d9f-013c-83aa-b50f-8e7d7fd8323a",
    "https://github.com/user123/repo456",
    "https://www.amazon.com/dp/B08F7PTF53",
    "https://en.wikipedia.org/wiki/2023_in_science",
    "https://www.nytimes.com/2023/10/12/world/article.html",
    "https://www.reddit.com/r/MachineLearning/comments/1789abc/d_how_to/",
]

phishing_urls = [
    "http://192.168.1.1/login-verify-account.php",
    "http://secure-update.paypal.com.login-verify.info",
    "http://www.update-chase-account.com/auth",
    "https://bit.ly/3x8jfA",
    "http://login.yahoo.com-update.net/verification",
    "http://10.0.0.1/secure/bank",
    "http://www.netflix-account-recovery.com",
    "http://verify-apple-id.secure-login-apple.com",
    "http://www.facebook.com.secure-login-page.info",
    "http://www.amazon.com-gift-card-claim.info",
    "http://www.google.com-login.info",
    "http://www.microsoft.com-office365-login.info",
    "http://www.linkedin.com-login-profile.info",
    "http://www.instagram.com-login-photo.info",
    "http://www.twitter.com-login-tweet.info",
    "http://www.reddit.com-login-post.info",
    "http://www.pinterest.com-login-pin.info",
    "http://www.tumblr.com-login-blog.info",
    "http://www.snapchat.com-login-snap.info",
    "http://www.whatsapp.com-login-message.info",
    "http://www.telegram.com-login-chat.info",
    "http://www.signal.com-login-secure.info",
    "http://www.discord.com-login-server.info",
    "http://www.skype.com-login-call.info",
    "http://www.zoom.com-login-meeting.info",
    "http://www.webex.com-login-conference.info",
    "http://www.slack.com-login-workspace.info",
    "http://www.trello.com-login-board.info",
    "http://www.asana.com-login-project.info",
    "http://www.jira.com-login-issue.info",
    "http://www.confluence.com-login-wiki.info",
    "http://www.github.com-login-repo.info",
    "http://www.gitlab.com-login-project.info",
    "http://www.bitbucket.com-login-repo.info",
    "http://www.docker.com-login-container.info",
    "http://www.kubernetes.com-login-cluster.info",
    "http://www.aws.com-login-console.info",
    "http://www.azure.com-login-portal.info",
    "http://www.gcp.com-login-console.info",
    "http://www.oracle.com-login-cloud.info",
    "http://www.ibm.com-login-cloud.info",
    "http://www.salesforce.com-login-crm.info",
    "http://www.hubspot.com-login-crm.info",
    "http://www.zendesk.com-login-support.info",
    "http://www.freshdesk.com-login-support.info",
    "http://www.servicenow.com-login-itsm.info",
    "http://www.workday.com-login-hr.info",
    "http://www.sap.com-login-erp.info",
    "http://www.oracle.com-login-erp.info",
    "http://www.netsuite.com-login-erp.info",
    "http://secure-update-verify.com/login",
    "http://bank-alert-security-update.com",
    "http://account-confirmation-required.net",
]

def generate_synthetic_dataset(output_path="dataset.csv"):
    data = []
    
    import string
    # Add 50 random legitimate URLs with digits and long lengths to balance the dataset
    # so the model doesn't associate long URLs or digits exclusively with phishing.
    for i in range(50):
        random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=40))
        legitimate_urls.append(f"https://www.example.com/item/{random_str}")
        
    for url in legitimate_urls:
        features = extract_features(url)
        features['url'] = url
        features['label'] = 0 # 0 for Legitimate
        data.append(features)
        
    for url in phishing_urls:
        features = extract_features(url)
        features['url'] = url
        features['label'] = 1 # 1 for Phishing
        data.append(features)
        
    # Shuffle the dataset
    random.seed(42)
    random.shuffle(data)
    
    df = pd.DataFrame(data)
    # Ensure 'url' and 'label' are first and last columns
    cols = ['url'] + [c for c in df.columns if c not in ['url', 'label']] + ['label']
    df = df[cols]
    
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} samples and saved to {output_path}")

if __name__ == "__main__":
    generate_synthetic_dataset()
