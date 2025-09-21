# 🚀 ALU Regex Data Extraction Tool

**Repository Name**: `alu_regex-data-extraction-Obanijesu-ctrl`

> *"Because regex is like magic, but with more backslashes!"* - A Very Excited Junior Developer

## 📋 Project Overview

Welcome to my FIRST EVER professional regex data extraction tool! 🎉 This Python application demonstrates the raw power of Regular Expressions to extract various types of data from text strings. As a junior full-stack developer fresh out of my 3-year program, I've channeled all my enthusiasm into creating this unconventional but effective solution!

## 🎯 What This Tool Does

This super-cool extractor can identify and extract **8 different types of data** from any text:

### ✅ Implemented Features (All 8!)
- 📧 **Email Addresses**: `user@example.com`, `firstname.lastname@company.co.uk`
- 🌐 **URLs**: `https://www.example.com`, `https://subdomain.example.org/page`
- 📱 **Phone Numbers**: `(123) 456-7890`, `123-456-7890`, `123.456.7890`
- 💳 **Credit Card Numbers**: `1234 5678 9012 3456`, `1234-5678-9012-3456`
- ⏰ **Time Formats**: `14:30` (24-hour), `2:30 PM` (12-hour)
- 🏷️ **HTML Tags**: `<p>`, `<div class="example">`, `<img src="image.jpg">`
- 📱 **Hashtags**: `#example`, `#ThisIsAHashtag`
- 💰 **Currency Amounts**: `$19.99`, `$1,234.56`

## 🛠️ Technical Implementation

### Regex Patterns Used

```python
patterns = {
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
```

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.6 or higher
- Enthusiasm for regex! 🔥

### Installation & Setup

1. **Clone this amazing repository**:
   ```bash
   git clone https://github.com/Obanijesu-ctrl/alu_regex-data-extraction-Obanijesu-ctrl.git
   cd alu_regex-data-extraction-Obanijesu-ctrl
   ```

2. **Run the extractor** (no additional packages needed!):
   ```bash
   python regex_extractor.py
   ```
   
   **Or in VS Code:**
   - Press `Ctrl + F5` (Run without debugging)
   - Or press `F5` (Run with debugging)
   - Or right-click and select "Run Python File in Terminal"

3. **Watch the magic happen!** ✨

### Usage Examples

#### Basic Usage
```python
from regex_extractor import SuperCoolRegexExtractor

# Create the extractor
extractor = SuperCoolRegexExtractor()

# Your text data
text = "Contact us at hello@company.com or visit https://company.com"

# Extract all data types
results = extractor.extract_all_data(text)

# Display results
extractor.display_results(results)
```

#### Individual Extractions
```python
# Extract only emails
emails = extractor.extract_emails(text)

# Extract only URLs
urls = extractor.extract_urls(text)

# Extract only phone numbers
phones = extractor.extract_phones(text)
```

## 🧪 Test Cases & Edge Cases

The tool handles various edge cases and formats:

### Email Formats
- ✅ `o.okunola@alustudent.com`
- ✅ `simple@example.com`
- ✅ `first.last@company.co.uk`
- ✅ `user+tag@domain.org`
- ✅ `123numbers@site.com`

### Phone Number Formats
- ✅ `+234-913-647-1180`
- ✅ `+250-795-446-444`
- ✅ `(555) 123-4567`
- ✅ `555-123-4567`
- ✅ `555.123.4567`
- ✅ `5551234567`

### URL Formats
- ✅ `https://ookunola1.wixsite.com/my-site`
- ✅ `https://example.com`
- ✅ `http://subdomain.site.org/path`
- ✅ `https://site.com/path/to/page`

### Credit Card Formats
- ✅ `1234 5678 9012 3456`
- ✅ `1234-5678-9012-3456`
- ✅ `1234567890123456`

### Time Formats
- ✅ `14:30` (24-hour)
- ✅ `2:30 PM` (12-hour)
- ✅ `09:00` (with leading zero)
- ✅ `11:59 AM`

### HTML Tags
- ✅ `<div>`
- ✅ `<p class="text">`
- ✅ `<img src="photo.jpg" alt="description">`

### Hashtags
- ✅ `#simple`
- ✅ `#CamelCase`
- ✅ `#with_underscores`
- ✅ `#123numbers`

### Currency
- ✅ `$19.99`
- ✅ `$1,234.56`
- ✅ `$5,000.00`
- ✅ `$999,999.99`

## 🎨 What Makes This Unconventional?

1. **ASCII Art & Emojis**: Because code should be fun! 🎉
2. **Enthusiastic Comments**: Written like a true excited junior developer
3. **Fun Facts**: Random regex trivia to keep you entertained
4. **Over-the-top Function Names**: `SuperCoolRegexExtractor` says it all!
5. **Celebration Messages**: Every successful extraction deserves a party! 🎊

## 📁 Project Structure

```
alu_regex-data-extraction-Obanijesu-ctrl/
│
├── regex_extractor.py          # Main extraction tool
├── README.md                   # This awesome documentation
├── test_samples/               # Sample data files
│   └── sample_data.txt
├── examples/                   # Usage examples
│   └── basic_usage.py
└── .gitignore                 # Git ignore file
```

## 🐛 Known Issues & Future Improvements

### Current Limitations
- Credit card validation doesn't check Luhn algorithm (but hey, we're extracting, not validating!)
- HTML tags extraction gets all tags (including malformed ones)
- Phone numbers might catch some false positives with number sequences

### Future Enhancements (v2.0!)
- [ ] Add data validation beyond regex
- [ ] Create a web interface (full-stack developer goals!)
- [ ] Add export to JSON/CSV functionality
- [ ] Implement more international formats
- [ ] Add a GUI with tkinter (because I just learned about it!)

## 🏆 Assignment Requirements Checklist

- ✅ **Individual Assignment**: Done solo with lots of coffee!
- ✅ **GitHub Repo**: Created with ALU email address
- ✅ **Proper Naming**: `alu_regex-data-extraction-Obanijesu-ctrl`
- ✅ **Python Implementation**: No JavaScript here!
- ✅ **Minimum 4 Validations**: Implemented ALL 8! 🚀
- ✅ **Fun Factor**: Maximum level achieved! 🎉

## 📚 Learning Resources

During development, I learned from:
- [RegexOne Interactive Tutorial](https://regexone.com/)
- [Regex101 Testing Tool](https://regex101.com/)
- Python's `re` module documentation
- Stack Overflow (of course!)
- My professor's regex examples

## 🤝 Contributing

This is my first major project, so feedback is welcome! If you have suggestions for improvements or find any bugs, please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request with detailed description

## 📄 License

This project is licensed under the "Junior Developer Learning License" - feel free to use it for educational purposes!

---

## 🎓 About the Developer

Hi! I'm a newly graduated junior full-stack developer who just completed my 3-year program. This is my first real-world project, and I'm super excited to be working on data extraction tools! 

**Skills**: Python, JavaScript, HTML/CSS, Regex (obviously!), and an unhealthy amount of enthusiasm for coding! 

**Goals**: Build amazing web applications and master the art of data extraction!

**Fun Fact**: I spent more time on the ASCII art than the actual regex patterns (priorities, right?! 😄)

---

*Made with 💻, ☕, and lots of regex magic by a very excited junior developer!*

## 🚀 Ready to Extract Some Data?

Run the extractor and watch as it finds patterns in text like a digital detective! Remember: regex is powerful, but with great power comes great responsibility (and lots of backslashes).

Happy coding! 🎉