"""
🚀 ULTIMATE REGEX DATA EXTRACTION TOOL 🚀
Author: A Very Excited Junior Full Stack Developer
Version: 1.0 (My First Real Project!)

This tool extracts data using the POWER OF REGEX! 
Because who needs fancy libraries when you have regex magic? ✨
"""

import re
import random
from typing import List, Dict, Any

class SuperCoolRegexExtractor:
    """
    The most AWESOME regex extractor ever created by a junior dev!
    Features ASCII art, emojis, and LOTS of enthusiasm! 🎉
    """
    
    def __init__(self):
        print("""
        ╔══════════════════════════════════════════╗
        ║     🔥 REGEX POWER ACTIVATED! 🔥         ║
        ║                                          ║
        ║   Extracting data like a BOSS! 💪        ║
        ╚══════════════════════════════════════════╝
        """)
        
        # Storing our POWERFUL regex patterns! 
        # (I spent 3 hours on Stack Overflow perfecting these)
        self.patterns = {
            'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'url': r'https?://(?:[-\w.])+(?:\.[a-zA-Z]{2,})+(?:/[^\s]*)?',
            'phone': r'[+]?\d{1,4}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            'credit_card': r'\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b',
            'time_24h': r'\b([0-1]?[0-9]|2[0-3]):[0-5][0-9]\b',
            'time_12h': r'\b(1[0-2]|0?[1-9]):[0-5][0-9]\s?(AM|PM|am|pm)\b',
            'html_tags': r'<[^>]+>',
            'hashtags': r'#[A-Za-z0-9_]+',
            'currency': r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'
        }
        
        # Fun facts about regex (because I just learned them!)
        self.fun_facts = [
            "Did you know? Regex stands for Regular Expression! 🤓",
            "Fun fact: The * symbol means 'zero or more'! Mind = blown! 🤯",
            "Regex was invented in the 1950s! That's older than my professor! 👴",
            "The dot (.) matches any character except newline! So powerful! ⚡",
            "Square brackets [] create character classes! Revolutionary! 📚"
        ]
    
    def extract_emails(self, text: str) -> List[str]:
        """Extract email addresses - because everyone needs to slide into DMs! 📧"""
        print("🔍 Hunting for email addresses...")
        emails = re.findall(self.patterns['email'], text)
        if emails:
            print(f"💌 Found {len(emails)} email(s)! Time to send some newsletters!")
        return emails
    
    def extract_urls(self, text: str) -> List[str]:
        """Extract URLs - finding all the cool websites! 🌐"""
        print("🕷️ Web crawling for URLs...")
        urls = re.findall(self.patterns['url'], text)
        if urls:
            print(f"🔗 Discovered {len(urls)} URL(s)! Ready to click them all!")
        return urls
    
    def extract_phones(self, text: str) -> List[str]:
        """Extract phone numbers - because we're always calling! 📱"""
        print("☎️ Dialing for phone numbers...")
        phones = re.findall(self.patterns['phone'], text)
        if phones:
            print(f"📞 Connected to {len(phones)} phone number(s)! Ring ring!")
        return phones
    
    def extract_credit_cards(self, text: str) -> List[str]:
        """Extract credit card numbers - for legitimate business purposes only! 💳"""
        print("💳 Scanning for payment methods...")
        cards = re.findall(self.patterns['credit_card'], text)
        if cards:
            print(f"💰 Located {len(cards)} credit card(s)! Time to go shopping! (kidding!)")
        return cards
    
    def extract_times(self, text: str) -> Dict[str, List[str]]:
        """Extract time formats - because timing is everything! ⏰"""
        print("🕐 Time hunting in progress...")
        times_24h = re.findall(self.patterns['time_24h'], text)
        times_12h_raw = re.findall(self.patterns['time_12h'], text)
        
        # Fix the tuple unpacking issue for 12-hour format
        times_12h = []
        for time_match in times_12h_raw:
            if isinstance(time_match, tuple) and len(time_match) >= 3:
                times_12h.append(f"{time_match[0]}:{time_match[1]} {time_match[2]}")
            else:
                times_12h.append(str(time_match))
        
        total_times = len(times_24h) + len(times_12h)
        if total_times > 0:
            print(f"⏰ Captured {total_times} time(s)! Always on schedule!")
        
        return {
            '24_hour': times_24h,
            '12_hour': times_12h
        }
    
    def extract_html_tags(self, text: str) -> List[str]:
        """Extract HTML tags - building the web one tag at a time! 🏗️"""
        print("🏷️ Tag hunting expedition...")
        tags = re.findall(self.patterns['html_tags'], text)
        if tags:
            print(f"📝 Collected {len(tags)} HTML tag(s)! Ready to build websites!")
        return tags
    
    def extract_hashtags(self, text: str) -> List[str]:
        """Extract hashtags - going viral one # at a time! 🔥"""
        print("# Hashtag hunting season...")
        hashtags = re.findall(self.patterns['hashtags'], text)
        if hashtags:
            print(f"📱 Trending with {len(hashtags)} hashtag(s)! #Awesome!")
        return hashtags
    
    def extract_currency(self, text: str) -> List[str]:
        """Extract currency amounts - show me the money! 💵"""
        print("💵 Money hunting expedition...")
        currency = re.findall(self.patterns['currency'], text)
        if currency:
            print(f"💰 Ka-ching! Found {len(currency)} currency amount(s)!")
        return currency
    
    def extract_all_data(self, text: str) -> Dict[str, Any]:
        """
        THE ULTIMATE DATA EXTRACTION FUNCTION! 🚀
        This is where the magic happens!
        """
        print("\n" + "="*50)
        print("🎯 INITIATING FULL DATA EXTRACTION PROTOCOL!")
        print("="*50)
        
        # Share a random fun fact because why not?
        print(f"💡 {random.choice(self.fun_facts)}")
        print()
        
        results = {
            'emails': self.extract_emails(text),
            'urls': self.extract_urls(text),
            'phones': self.extract_phones(text),
            'credit_cards': self.extract_credit_cards(text),
            'times': self.extract_times(text),
            'html_tags': self.extract_html_tags(text),
            'hashtags': self.extract_hashtags(text),
            'currency': self.extract_currency(text)
        }
        
        print("\n" + "="*50)
        print("🎊 DATA EXTRACTION COMPLETE! MISSION ACCOMPLISHED!")
        print("="*50)
        
        return results
    
    def display_results(self, results: Dict[str, Any]) -> None:
        """Display results in the most EPIC way possible! 🎨"""
        print("\n🎨 PRESENTING YOUR EXTRACTED DATA MASTERPIECE! 🎨\n")
        
        for data_type, data in results.items():
            if data_type == 'times':
                print(f"⏰ {data_type.upper().replace('_', ' ')}:")
                if data['24_hour']:
                    print(f"   📅 24-hour format: {data['24_hour']}")
                if data['12_hour']:
                    print(f"   🕐 12-hour format: {data['12_hour']}")
            elif data:
                print(f"🎯 {data_type.upper().replace('_', ' ')}: {data}")
            print()

def main():
    """The main function where all the magic begins! ✨"""
    extractor = SuperCoolRegexExtractor()
    
    # Sample data to test our AMAZING regex skills!
    # (I made this up myself - pretty realistic, right?)
    sample_data = """
    Hey there! Contact me at o.okunola@alustudent.com or visit my website at https://ookunola1.wixsite.com/my-site
    
    Call me at +234-913-647-1180 or +250-795-446-444 if you need anything!
    My backup number is 555-111-2222.
    
    Payment accepted via credit card: 1234 5678 9012 3456 or 4567-8901-2345-6789
    
    Meeting scheduled for 14:30 today, or 2:30 PM if you prefer 12-hour format.
    Don't forget the 9:00 AM call tomorrow!
    
    Check out this HTML: <div class="container"><p>Hello World!</p></div>
    Also this image tag: <img src="photo.jpg" alt="My awesome photo">
    
    Follow me on social media! #WebDevelopment #RegexMaster #CodingLife #FirstYearStudent
    
    Prices: Software license costs $299.99, premium package is $1,234.56
    Special offer: only $19.99 today! Don't miss out on our $5,000.00 enterprise solution!
    
    Additional contacts: jane.smith@company.co.uk, support@techstartup.io
    More websites: https://github.com/Obanijesu-ctrl https://ookunola1.wixsite.com/my-site
    """
    
    print("📄 SAMPLE DATA LOADED! Ready for extraction...\n")
    print("=" * 60)
    print("SAMPLE TEXT:")
    print("=" * 60)
    print(sample_data)
    print("=" * 60)
    
    # Extract all the data!
    results = extractor.extract_all_data(sample_data)
    
    # Display the beautiful results!
    extractor.display_results(results)
    
    # Final celebration!
    print("🎉" * 20)
    print("SUCCESS! You just witnessed the power of regex!")
    print("From a junior developer with BIG dreams! 💫")
    print("🎉" * 20)

if __name__ == "__main__":
    main()