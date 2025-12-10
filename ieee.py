import os
from datetime import datetime

def get_authors():
    authors = []
    print("\nEnter author information:")
    
    while True:
        first_name = input("Enter author's first name (or press Enter to finish): ").strip()
        if not first_name:
            if not authors:
                print("Please enter at least one author.")
                continue
            break
        last_name = input("Enter author's last name: ").strip()
        if last_name:
            # IEEE format: F. Lastname or F. M. Lastname
            initials = ". ".join([name[0].upper() for name in first_name.split()]) + "."
            authors.append(f"{initials} {last_name}")
        else:
            authors.append(f"{first_name}")

    return authors

def format_authors(authors, citation_type="reference"):
    if not authors:
        return None
    
    if citation_type == "intext":
        # IEEE in-text is just [1], [2], etc. - handled separately
        return None
    
    # IEEE reference format
    if len(authors) == 1:
        return authors[0]
    elif len(authors) <= 6:
        return ", ".join(authors[:-1]) + ", and " + authors[-1]
    else:
        # More than 6 authors: list first author et al.
        return authors[0] + " et al."

def get_year():
    while True:
        year = input("Publication year: ").strip()
        if not year:
            return ""
        if year.isdigit() and len(year) == 4:
            return year
        print("Please enter a valid 4-digit year or press Enter to skip.")

def get_month():
    months = {
        '1': 'Jan.', '2': 'Feb.', '3': 'Mar.', '4': 'Apr.',
        '5': 'May', '6': 'Jun.', '7': 'Jul.', '8': 'Aug.',
        '9': 'Sep.', '10': 'Oct.', '11': 'Nov.', '12': 'Dec.'
    }
    month_num = input("Publication month (1-12): ").strip()
    return months.get(month_num, "")

def save_citation(reference, citation_number, source_type):
    filename = "ieee_citations.txt"
    file_exists = os.path.exists(filename)
    
    with open(filename, "a", encoding="utf-8") as file:
        if not file_exists:
            file.write("IEEE Style Citations\n")
            file.write("=" * 50 + "\n")
            file.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write("=" * 50 + "\n\n")
        
        file.write(f"[{citation_number}] Type: {source_type}\n")
        file.write(f"Reference: {reference}\n")
        file.write(f"In-text: [{citation_number}]\n")
        file.write("-" * 80 + "\n\n")
    
    return filename

def create_book_citation():
    print("\n📚 Book")
    authors = get_authors()
    title = input("Book title: ").strip()
    edition = input("Edition (e.g., 2nd): ").strip()
    city = input("City: ").strip()
    publisher = input("Publisher: ").strip()
    year = get_year()

    # IEEE Book format: [#] F. Lastname, Book Title, edition. City: Publisher, year.
    citation_parts = []
    
    if authors:
        citation_parts.append(format_authors(authors) + ",")
    
    if title:
        citation_parts.append(f"{title},")
    
    if edition:
        citation_parts.append(f"{edition} ed.,")
    
    if city and publisher:
        citation_parts.append(f"{city}: {publisher},")
    elif city:
        citation_parts.append(f"{city},")
    elif publisher:
        citation_parts.append(f"{publisher},")
    
    if year:
        citation_parts.append(f"{year}.")
    
    citation = " ".join(citation_parts)
    if not citation.endswith('.'):
        citation += '.'
    
    return citation, "Book"

def create_article_citation():
    print("\n📄 Journal Article")
    authors = get_authors()
    title = input("Article title: ").strip()
    journal = input("Journal: ").strip()
    volume = input("Volume: ").strip()
    issue = input("Issue: ").strip()
    pages = input("Pages (e.g., 123-130): ").strip()
    month = get_month()
    year = get_year()

    # IEEE Journal format: [#] F. Lastname, "Article title," Journal, vol. X, no. Y, pp. Z-Z, Mon. year.
    citation_parts = []
    
    if authors:
        citation_parts.append(format_authors(authors) + ",")
    
    if title:
        citation_parts.append(f'"{title},"')
    
    if journal:
        citation_parts.append(f"{journal},")
    
    if volume:
        citation_parts.append(f"vol. {volume},")
    
    if issue:
        citation_parts.append(f"no. {issue},")
    
    if pages:
        citation_parts.append(f"pp. {pages},")
    
    date_parts = []
    if month:
        date_parts.append(month)
    if year:
        date_parts.append(year)
    
    if date_parts:
        citation_parts.append(" ".join(date_parts) + ".")
    
    citation = " ".join(citation_parts)
    if not citation.endswith('.'):
        citation += '.'
    
    return citation, "Journal Article"

def create_website_citation():
    print("\n🌐 Website")
    authors = get_authors()
    if not authors:
        org_author = input("Organization: ").strip()
        authors = [org_author] if org_author else []
    
    title = input("Page title: ").strip()
    site_name = input("Website name: ").strip()
    year = get_year()
    url = input("URL: ").strip()
    accessed = input("Accessed date (e.g., Jan. 15, 2024): ").strip()

    # IEEE Website format: [#] F. Lastname, "Title," Website. url (accessed Mon. DD, YYYY).
    citation_parts = []
    
    if authors:
        citation_parts.append(format_authors(authors) + ",")
    
    if title:
        citation_parts.append(f'"{title},"')
    
    if site_name:
        citation_parts.append(f"{site_name}.")
    
    if url:
        citation_parts.append(url)
    
    if accessed:
        citation_parts.append(f"(accessed {accessed}).")
    
    citation = " ".join(citation_parts)
    if not citation.endswith('.'):
        citation += '.'
    
    return citation, "Website"

def create_conference_citation():
    print("\n🎤 Conference Paper")
    authors = get_authors()
    title = input("Paper title: ").strip()
    conference = input("Conference name: ").strip()
    location = input("Location: ").strip()
    year = get_year()
    pages = input("Pages: ").strip()

    # IEEE Conference format: [#] F. Lastname, "Title," in Proc. Conference, Location, year, pp. X-Y.
    citation_parts = []
    
    if authors:
        citation_parts.append(format_authors(authors) + ",")
    
    if title:
        citation_parts.append(f'"{title},"')
    
    if conference:
        citation_parts.append(f"in {conference},")
    
    if location:
        citation_parts.append(f"{location},")
    
    if year:
        citation_parts.append(f"{year},")
    
    if pages:
        citation_parts.append(f"pp. {pages}.")
    
    citation = " ".join(citation_parts)
    if not citation.endswith('.'):
        citation += '.'
    
    return citation, "Conference Paper"

def create_thesis_citation():
    print("\n🎓 Thesis/Dissertation")
    authors = get_authors()
    title = input("Thesis title: ").strip()
    degree = input("Degree type (e.g., Ph.D. dissertation, M.S. thesis): ").strip()
    department = input("Department: ").strip()
    institution = input("Institution: ").strip()
    location = input("Location: ").strip()
    year = get_year()

    # IEEE Thesis format: [#] F. Lastname, "Title," degree type, Dept., Univ., Location, year.
    citation_parts = []
    
    if authors:
        citation_parts.append(format_authors(authors) + ",")
    
    if title:
        citation_parts.append(f'"{title},"')
    
    if degree:
        citation_parts.append(f"{degree},")
    
    if department:
        citation_parts.append(f"{department},")
    
    if institution:
        citation_parts.append(f"{institution},")
    
    if location:
        citation_parts.append(f"{location},")
    
    if year:
        citation_parts.append(f"{year}.")
    
    citation = " ".join(citation_parts)
    if not citation.endswith('.'):
        citation += '.'
    
    return citation, "Thesis/Dissertation"

def create_standard_citation():
    print("\n📋 Standard")
    title = input("Standard title/number: ").strip()
    year = get_year()

    # IEEE Standard format: [#] Standard Title, year.
    citation_parts = []
    
    if title:
        citation_parts.append(f"{title},")
    
    if year:
        citation_parts.append(f"{year}.")
    
    citation = " ".join(citation_parts)
    if not citation.endswith('.'):
        citation += '.'
    
    return citation, "Standard"

def create_patent_citation():
    print("\n⚖️ Patent")
    inventors = get_authors()
    title = input("Patent title: ").strip()
    patent_num = input("Patent number: ").strip()
    month = get_month()
    day = input("Day: ").strip()
    year = get_year()

    # IEEE Patent format: [#] F. Lastname, "Title," Patent Number, Mon. DD, year.
    citation_parts = []
    
    if inventors:
        citation_parts.append(format_authors(inventors) + ",")
    
    if title:
        citation_parts.append(f'"{title},"')
    
    if patent_num:
        citation_parts.append(f"{patent_num},")
    
    date_parts = []
    if month:
        date_parts.append(month)
    if day:
        date_parts.append(f"{day},")
    if year:
        date_parts.append(f"{year}.")
    
    if date_parts:
        citation_parts.append(" ".join(date_parts))
    
    citation = " ".join(citation_parts)
    if not citation.endswith('.'):
        citation += '.'
    
    return citation, "Patent"

def create_report_citation():
    print("\n📊 Technical Report")
    authors = get_authors()
    if not authors:
        org_author = input("Organization: ").strip()
        authors = [org_author] if org_author else []
    
    title = input("Report title: ").strip()
    institution = input("Institution: ").strip()
    location = input("Location: ").strip()
    report_num = input("Report number: ").strip()
    year = get_year()

    # IEEE Report format: [#] F. Lastname, "Title," Institution, Location, Rep. Number, year.
    citation_parts = []
    
    if authors:
        citation_parts.append(format_authors(authors) + ",")
    
    if title:
        citation_parts.append(f'"{title},"')
    
    if institution:
        citation_parts.append(f"{institution},")
    
    if location:
        citation_parts.append(f"{location},")
    
    if report_num:
        citation_parts.append(f"{report_num},")
    
    if year:
        citation_parts.append(f"{year}.")
    
    citation = " ".join(citation_parts)
    if not citation.endswith('.'):
        citation += '.'
    
    return citation, "Technical Report"

def main():
    print("IEEE Citation Generator")
    print("=" * 40)

    citations = []
    citation_counter = 1
    
    functions = {
        '1': create_book_citation,
        '2': create_article_citation,
        '3': create_website_citation,
        '4': create_conference_citation,
        '5': create_thesis_citation,
        '6': create_standard_citation,
        '7': create_patent_citation,
        '8': create_report_citation
    }

    while True:
        print("\nSource types:")
        print("1. Book")
        print("2. Journal Article")
        print("3. Website")
        print("4. Conference Paper")
        print("5. Thesis/Dissertation")
        print("6. Standard")
        print("7. Patent")
        print("8. Technical Report")
        print("9. View All")
        print("10. Exit")

        choice = input("\nChoose: ").strip()

        if choice in functions:
            try:
                reference, source_type = functions[choice]()
                citation_num = citation_counter
                citations.append((reference, citation_num, source_type))
                filename = save_citation(reference, citation_num, source_type)
                citation_counter += 1
                
                print("\n" + "="*40)
                print(f"REFERENCE [{citation_num}]:")
                print(reference)
                print("\nIN-TEXT CITATION:")
                print(f"[{citation_num}]")
                print(f"\nSaved to {filename}")
                
            except Exception as e:
                print(f"Error: {e}")
                
        elif choice == '9':
            if not citations:
                print("\nNo citations yet.")
            else:
                print("\n" + "="*50)
                print("ALL CITATIONS (IEEE FORMAT)")
                print("="*50)
                for ref, num, source_type in citations:
                    print(f"\n[{num}] {ref}")
                    
        elif choice == '10':
            if citations:
                print(f"\nGenerated {len(citations)} citations")
                print("\nTo cite in text, use: [1], [2], [3], etc.")
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()