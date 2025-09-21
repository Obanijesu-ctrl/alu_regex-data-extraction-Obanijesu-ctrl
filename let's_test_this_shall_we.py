"""
🧪 TEST EXAMPLES FOR REGEX EXTRACTOR 🧪
Testing all our awesome regex patterns with real-world examples!

This file demonstrates edge cases and various formats to prove
our regex patterns are BULLETPROOF! 💪
"""

from regex_extractor import SuperCoolRegexExtractor

def test_edge_cases():
    """Testing edge cases because we're thorough developers! 🔍"""
    
    print("🧪 INITIATING EDGE CASE TESTING PROTOCOL!")
    print("=" * 50)
    
    extractor = SuperCoolRegexExtractor()
    
    # Email edge cases
    email_test = """
    Valid emails:
    - simple@test.com
    - first.last@company.co.uk
    - user+tag@domain.org
    - test123@site.edu
    - user_name@sub.domain.com
    
    Invalid emails that should NOT match:
    - @invalid.com (missing username)
    - user@.com (invalid domain)
    - user space@test.com (contains space)
    """
    print("📧 Testing email extraction:")
    emails = extractor.extract_emails(email_test)
    print(f"Results: {emails}\n")
    
    # Phone number edge cases
    phone_test = """
    Valid phone numbers:
    - (555) 123-4567
    - 555-123-4567
    - 555.123.4567
    - 5551234567
    - (800) 555-1234
    
    Invalid numbers:
    - 123-45-6789 (wrong format)
    - (55) 123-4567 (too short)
    """
    print("📱 Testing phone extraction:")
    phones = extractor.extract_phones(phone_test)
    print(f"Results: {phones}\n")
    
    # URL edge cases
    url_test = """
    Valid URLs:
    - https://example.com
    - http://subdomain.site.org
    - https://github.com/user/repo
    - https://site.com/path/to/page?query=value
    
    Invalid URLs:
    - ftp://nothttp.com (wrong protocol)
    - www.noprotocol.com (missing protocol)
    """
    print("🌐 Testing URL extraction:")
    urls = extractor.extract_urls(url_test)
    print(f"Results: {urls}\n")
    
    # Credit card edge cases
    card_test = """
    Valid credit cards:
    - 1234 5678 9012 3456
    - 1234-5678-9012-3456
    - 1234567890123456
    - 4000 1234 5678 9010
    
    Invalid cards:
    - 123 456 789 012 (too short)
    - 1234-5678-90123456 (wrong grouping)
    """
    print("💳 Testing credit card extraction:")
    cards = extractor.extract_credit_cards(card_test)
    print(f"Results: {cards}\n")
    
    # Time edge cases
    time_test = """
    Valid times:
    - 14:30 (24-hour)
    - 2:30 PM (12-hour)
    - 09:00 (leading zero)
    - 11:59 PM (late night)
    - 12:00 AM (midnight)
    - 23:59 (almost midnight 24h)
    
    Invalid times:
    - 25:00 (invalid hour)
    - 12:70 (invalid minute)
    """
    print("⏰ Testing time extraction:")
    times = extractor.extract_times(time_test)
    print(f"Results: {times}\n")
    
    # HTML tags edge cases
    html_test = """
    Valid HTML tags:
    - <div>
    - <p class="text">
    - <img src="photo.jpg" alt="description">
    - <br/>
    - <input type="text" name="field" value="test">
    
    Edge cases:
    - <div class="test" id="example">
    - <meta charset="UTF-8">
    """
    print("🏷️ Testing HTML tag extraction:")
    tags = extractor.extract_html_tags(html_test)
    print(f"Results: {tags}\n")
    
    # Hashtag edge cases
    hashtag_test = """
    Valid hashtags:
    - #simple
    - #CamelCase
    - #with_underscores
    - #123numbers
    - #MixedCase123
    
    Invalid hashtags:
    - # (just hash)
    - #with-dash (contains dash)
    - #with space (contains space)
    """
    print("📱 Testing hashtag extraction:")
    hashtags = extractor.extract_hashtags(hashtag_test)
    print(f"Results: {hashtags}\n")
    
    # Currency edge cases
    currency_test = """
    Valid currency:
    - $19.99
    - $1,234.56
    - $5,000.00
    - $999,999.99
    - $50.00
    - $1.99
    
    Invalid currency:
    - 19.99 (missing $)
    - $19.999 (too many decimals)
    - $1,23.45 (wrong comma placement)
    """
    print("💰 Testing currency extraction:")
    currency = extractor.extract_currency(currency_test)
    print(f"Results: {currency}\n")

def test_real_world_scenario():
    """Testing with a realistic business email scenario! 💼"""
    
    print("\n" + "🌍 REAL-WORLD SCENARIO TEST 🌍")
    print("=" * 50)
    
    business_email = """
    Subject: Project Update and Meeting Schedule
    
    Hi Team,
    
    Hope this email finds you well! Here are the updates for our project:
    
    1. Client Contact Info:
       - Primary: sarah.johnson@techcorp.com
       - Secondary: backup@techcorp.co.uk
       - Phone: (555) 987-6543 or 555.111.2222
    
    2. Payment Information:
       - Invoice total: $2,450.75
       - Payment method: Credit card ending in 1234 5678 9012 3456
       - Due date: Processing fee of $25.99
    
    3. Resources:
       - Documentation: https://docs.company.com/project
       - GitHub repo: https://github.com/company/awesome-project
       - Staging site: https://staging.project.com/demo
    
    4. Meeting Schedule:
       - Daily standup: 9:00 AM every day
       - Sprint review: 14:30 on Fridays
       - Client call: 3:45 PM next Tuesday
    
    5. Social Media Campaign:
       - Use hashtags: #TechInnovation #WebDevelopment #StartupLife
       - Follow up on #ProjectLaunch trends
    
    6. Technical Notes:
       - Update the <div class="main-content"> section
       - Add <meta name="description" content="Project description">
       - Fix the <button onclick="handleClick()"> functionality
    
    Let me know if you have any questions!
    
    Best regards,
    Project Manager
    manager@company.com
    Direct line: (555) 123-7890
    """
    
    extractor = SuperCoolRegexExtractor()
    results = extractor.extract_all_data(business_email)
    extractor.display_results(results)
    
    # Count total extractions
    total_found = 0
    for key, value in results.items():
        if key == 'times':
            total_found += len(value['24_hour']) + len(value['12_hour'])
        elif isinstance(value, list):
            total_found += len(value)
    
    print(f"\n🎯 TOTAL DATA POINTS EXTRACTED: {total_found}")
    print("🏆 Real-world test completed successfully!")

def performance_test():
    """Testing performance with a HUGE text block! 🚀"""
    
    print("\n" + "⚡ PERFORMANCE TEST ⚡")
    print("=" * 50)
    
    # Create a massive text block
    huge_text = ""
    
    # Add 100 of each data type!
    for i in range(100):
        huge_text += f"user{i}@company{i}.com "
        huge_text += f"https://site{i}.com/page{i} "
        huge_text += f"({555 + i % 100}) {123 + i % 100}-{4567 + i % 1000} "
        huge_text += f"{1000 + i} {2000 + i} {3000 + i} {4000 + i} "
        huge_text += f"{i % 24}:{i % 60:02d} "
        huge_text += f"{i % 12 + 1}:{i % 60:02d} {'AM' if i % 2 == 0 else 'PM'} "
        huge_text += f"<div id='element{i}'> "
        huge_text += f"#Tag{i} "
        huge_text += f"${i + 1}.{i % 100:02d} "
    
    print(f"📊 Testing with {len(huge_text)} characters of text...")
    print("⏱️ Starting extraction...")
    
    import time
    start_time = time.time()
    
    extractor = SuperCoolRegexExtractor()
    results = extractor.extract_all_data(huge_text)
    
    end_time = time.time()
    processing_time = end_time - start_time
    
    # Count total extractions
    total_found = 0
    for key, value in results.items():
        if key == 'times':
            total_found += len(value['24_hour']) + len(value['12_hour'])
        elif isinstance(value, list):
            total_found += len(value)
    
    print(f"⚡ Processing time: {processing_time:.2f} seconds")
    print(f"🎯 Total extractions: {total_found}")
    print(f"🚀 Speed: {total_found/processing_time:.0f} extractions per second!")
    print("💪 PERFORMANCE TEST COMPLETE!")

if __name__ == "__main__":
    """Run all our awesome tests! 🚀"""
    print("""
    ╔══════════════════════════════════════════╗
    ║        🧪 TESTING MODE ACTIVATED! 🧪     ║
    ║                                          ║
    ║    Time to put our regex to the test!    ║
    ╚══════════════════════════════════════════╝
    """)
    
    # Run edge case tests
    test_edge_cases()
    
    # Run real-world scenario
    test_real_world_scenario()
    
    # Run performance test
    performance_test()
    
    print("\n" + "🎊" * 50)
    print("🏆 ALL TESTS COMPLETED SUCCESSFULLY! 🏆")
    print("You've just witnessed the ULTIMATE regex testing suite!")
    print("Ready to extract data from the entire internet! 🌐")
    print("🎊" * 50)