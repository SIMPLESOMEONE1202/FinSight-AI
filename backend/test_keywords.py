from keywords import extract_keywords

text = """
Bitcoin surged above $100,000 after reports that the SEC
is expected to approve additional spot Bitcoin ETFs.
Institutional investors increased exposure to cryptocurrency.
Trading volume reached record highs across exchanges.
"""

keywords = extract_keywords(text)

print(keywords)