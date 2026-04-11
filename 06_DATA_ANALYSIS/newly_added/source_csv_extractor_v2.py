#!/usr/bin/env python3
"""
NotebookLM Source CSV Extractor - V2 (Improved)
Learnings from v1: Need more wait time, scrolling, and patience for lazy loading
"""

import csv
import sys
import time
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse

from patchright.sync_api import sync_playwright

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from auth_manager import AuthManager
from browser_utils import BrowserFactory

SKILL_DIR = Path(__file__).parent.parent
OUTPUT_DIR = SKILL_DIR / "extracted_sources"
OUTPUT_DIR.mkdir(exist_ok=True)


def wait_and_scroll(page, seconds=3):
    """Wait and scroll to trigger lazy loading"""
    print(f"  ⏳ Waiting {seconds}s and scrolling...")
    
    # Scroll down in chunks to trigger lazy loading
    for i in range(3):
        page.evaluate("window.scrollTo(0, document.body.scrollHeight / 3 * {})".format(i+1))
        time.sleep(seconds / 3)
    
    # Scroll back to top
    page.evaluate("window.scrollTo(0, 0)")
    time.sleep(1)


def take_screenshot(page, name):
    """Take screenshot for debugging"""
    screenshot_dir = OUTPUT_DIR / "screenshots"
    screenshot_dir.mkdir(exist_ok=True)
    screenshot_file = screenshot_dir / f"{name}_{datetime.now().strftime('%H%M%S')}.png"
    page.screenshot(path=str(screenshot_file))
    print(f"  📸 Screenshot: {screenshot_file.name}")


def extract_sources_to_csv_v2(notebook_url: str, notebook_name: str = "Unknown"):
    """
    V2: Improved extraction with better timing and patience
    """
    
    print(f"\n{'='*70}")
    print("🔍 NotebookLM Source Extractor V2 - CSV Export")
    print(f"{'='*70}")
    print(f"Notebook: {notebook_name}")
    print(f"URL: {notebook_url}")
    print(f"{'='*70}\n")
    
    # Check auth
    auth_manager = AuthManager()
    if not auth_manager.is_authenticated():
        print("❌ Not authenticated. Run: python scripts/run.py auth_manager.py setup")
        return None
    
    playwright = None
    context = None
    sources_data = []
    
    try:
        # Launch browser
        print("🌐 Launching browser (visible for debugging)...")
        playwright = sync_playwright().start()
        context = BrowserFactory.launch_persistent_context(
            playwright,
            headless=False  # Show browser to see what's happening
        )
        page = context.new_page()
        
        # Navigate to notebook
        print("📖 Opening notebook...")
        page.goto(notebook_url, wait_until='networkidle', timeout=60000)
        
        print("⏳ V2 IMPROVEMENT: Waiting 10 seconds for full page load...")
        time.sleep(10)
        
        take_screenshot(page, "01_initial_load")
        
        print("\n🔍 V2: Improved Source Search...\n")
        
        # V2 IMPROVEMENT: Scroll to load lazy content
        print("📜 V2: Scrolling to trigger lazy loading...")
        wait_and_scroll(page, seconds=5)
        take_screenshot(page, "02_after_scroll")
        
        # V2 IMPROVEMENT: Try to find and click sources panel with patience
        print("\n🎯 V2: Looking for Sources panel with patience...")
        sources_clicked = False
        
        # Try multiple selectors for sources button/tab
        sources_selectors = [
            'button:has-text("Sources")',
            '[role="tab"]:has-text("Sources")',
            '[aria-label*="source" i]',
            'button:has-text("sources")',
            'div:has-text("Sources") >> button',
            '[data-testid*="source"]'
        ]
        
        for selector in sources_selectors:
            try:
                print(f"  Trying selector: {selector}")
                element = page.wait_for_selector(selector, timeout=3000)
                if element:
                    print("  ✅ Found! Clicking...")
                    element.click()
                    sources_clicked = True
                    
                    # V2 IMPROVEMENT: Wait longer after clicking
                    print("  ⏳ V2: Waiting 8 seconds for sources to load...")
                    time.sleep(8)
                    
                    # Scroll sources panel if it appeared
                    wait_and_scroll(page, seconds=3)
                    take_screenshot(page, "03_sources_panel")
                    break
            except Exception:
                continue
        
        if sources_clicked:
            print("  ✅ Sources panel opened")
        else:
            print("  ⚠️  Could not find sources panel button")
        
        # V2 IMPROVEMENT: More comprehensive link extraction
        print("\n🔗 V2: Comprehensive link extraction...")
        all_links = page.query_selector_all('a[href]')
        print(f"  Total links on page: {len(all_links)}")
        
        source_links = []
        seen_urls = set()
        
        for link in all_links:
            try:
                href = link.get_attribute('href')
                if not href or href in seen_urls:
                    continue
                
                # V2: More comprehensive source detection
                is_source = any(pattern in href for pattern in [
                    'drive.google',
                    'docs.google',
                    'sheets.google',
                    'slides.google',
                    'youtube.com',
                    'youtu.be',
                    '.pdf',
                    'wikipedia',
                    'github.com',
                    'medium.com',
                    'arxiv.org',
                    'notion.so',
                    'dropbox.com',
                    'onedrive.live.com',
                    'box.com',
                    '.docx',
                    '.xlsx',
                    '.pptx'
                ])
                
                if is_source:
                    text = link.inner_text().strip()
                    
                    # V2: Get more context
                    context = ""
                    try:
                        # Try to get parent container text
                        parent = link.evaluate_handle('el => el.closest("article, div[class*=source], div[class*=card]")')
                        if parent:
                            context_elem = parent.as_element()
                            if context_elem:
                                context = context_elem.inner_text().strip()[:300]
                    except Exception:
                        pass
                    
                    source_links.append({
                        'url': href,
                        'title': text if text else 'Untitled',
                        'context': context
                    })
                    seen_urls.add(href)
                    
                    print(f"  ✓ Found source: {text[:50] if text else href[:50]}...")
            except Exception:
                continue
        
        print(f"\n  Total source links found: {len(source_links)}")
        
        # V2 IMPROVEMENT: Look for source metadata in page
        print("\n📋 V2: Looking for source metadata...")
        
        # Try to find source cards/items
        source_card_selectors = [
            '[class*="source-card"]',
            '[class*="source-item"]',
            '[data-testid*="source"]',
            'article',
            '[role="article"]',
            'div[class*="card"]'
        ]
        
        all_cards = []
        for selector in source_card_selectors:
            try:
                cards = page.query_selector_all(selector)
                if cards:
                    print(f"  Found {len(cards)} elements with: {selector}")
                    all_cards.extend(cards)
            except Exception:
                continue
        
        # Extract text from cards
        card_texts = []
        for card in all_cards[:50]:  # Limit to first 50 to avoid duplicates
            try:
                text = card.inner_text().strip()
                if text and 10 < len(text) < 500:
                    card_texts.append(text)
            except Exception:
                continue
        
        print(f"  Extracted text from {len(card_texts)} cards")
        
        # V2 IMPROVEMENT: Look for file names in page content
        print("\n📁 V2: Searching for file references...")
        page_text = page.inner_text()
        
        import re
        # Look for common file patterns
        file_patterns = [
            r'[\w\-\.]+\.pdf',
            r'[\w\-\.]+\.docx?',
            r'[\w\-\.]+\.xlsx?',
            r'[\w\-\.]+\.pptx?',
            r'[\w\-\.]+\.txt',
            r'[\w\-\.]+\.md'
        ]
        
        found_files = set()
        for pattern in file_patterns:
            matches = re.findall(pattern, page_text, re.IGNORECASE)
            found_files.update(matches)
        
        print(f"  Found {len(found_files)} file references")
        for f in list(found_files)[:10]:
            print(f"    • {f}")
        
        # Build comprehensive source database
        print("\n" + "="*70)
        print("📊 V2: Building enhanced source database...")
        print("="*70 + "\n")
        
        source_id = 1
        
        # Add source links
        for link_data in source_links:
            url = link_data['url']
            parsed_url = urlparse(url)
            
            source_entry = {
                'id': source_id,
                'notebook_name': notebook_name,
                'notebook_url': notebook_url,
                'source_title': link_data['title'],
                'source_url': url,
                'source_type': detect_source_type_v2(url),
                'domain': parsed_url.netloc,
                'path': parsed_url.path,
                'context': link_data.get('context', ''),
                'file_extension': get_file_extension(url),
                'extracted_at': datetime.now().isoformat(),
                'extraction_method': 'link_extraction_v2',
                'confidence': 'high'
            }
            
            sources_data.append(source_entry)
            source_id += 1
            
            print(f"✓ {source_id-1}. [{source_entry['source_type']}] {source_entry['source_title'][:60]}...")
        
        # Add file references as potential sources
        for filename in found_files:
            if not any(s['source_title'] == filename for s in sources_data):
                source_entry = {
                    'id': source_id,
                    'notebook_name': notebook_name,
                    'notebook_url': notebook_url,
                    'source_title': filename,
                    'source_url': '',
                    'source_type': f"File Reference ({get_file_extension(filename)})",
                    'domain': '',
                    'path': '',
                    'context': '',
                    'file_extension': get_file_extension(filename),
                    'extracted_at': datetime.now().isoformat(),
                    'extraction_method': 'filename_pattern_v2',
                    'confidence': 'medium'
                }
                
                sources_data.append(source_entry)
                source_id += 1
        
        print(f"\n{'='*70}")
        print(f"✅ V2 RESULTS: Total sources extracted: {len(sources_data)}")
        print(f"{'='*70}\n")
        
        # Save to CSV with enhanced columns
        if sources_data:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_name = notebook_name.replace(' ', '-').replace('/', '-')
            csv_file = OUTPUT_DIR / f"{safe_name}_sources_v2_{timestamp}.csv"
            
            # V2: Enhanced CSV columns
            fieldnames = [
                'id',
                'notebook_name',
                'notebook_url',
                'source_title',
                'source_url',
                'source_type',
                'file_extension',
                'domain',
                'path',
                'context',
                'extracted_at',
                'extraction_method',
                'confidence'
            ]
            
            with open(csv_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(sources_data)
            
            print(f"💾 V2 CSV saved to: {csv_file}")
            print(f"📊 Total rows: {len(sources_data)}")
            print(f"📁 Columns: {len(fieldnames)}")
            
            # Create enhanced markdown report
            md_file = csv_file.with_suffix('.md')
            create_v2_markdown_report(md_file, notebook_name, notebook_url, sources_data)
            print(f"📄 V2 Markdown report: {md_file}\n")
            
            return {
                'csv': str(csv_file),
                'markdown': str(md_file),
                'total_sources': len(sources_data),
                'sources': sources_data
            }
        else:
            print("⚠️  No sources extracted")
            return None
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return None
        
    finally:
        if context:
            try:
                print("\n⏸️  V2: Keeping browser open for 10 seconds for review...")
                time.sleep(10)
                context.close()
            except Exception:
                pass
        if playwright:
            try:
                playwright.stop()
            except Exception:
                pass


def get_file_extension(url_or_filename: str) -> str:
    """Extract file extension"""
    import os
    ext = os.path.splitext(url_or_filename.lower())[1]
    return ext.lstrip('.')


def detect_source_type_v2(url: str) -> str:
    """V2: Enhanced source type detection"""
    url_lower = url.lower()
    
    # Video
    if 'youtube.com' in url_lower or 'youtu.be' in url_lower:
        return 'YouTube Video'
    elif 'vimeo.com' in url_lower:
        return 'Vimeo Video'
    
    # Google
    elif 'drive.google.com/file' in url_lower:
        return 'Google Drive File'
    elif 'docs.google.com/document' in url_lower:
        return 'Google Doc'
    elif 'docs.google.com/spreadsheets' in url_lower:
        return 'Google Sheets'
    elif 'docs.google.com/presentation' in url_lower:
        return 'Google Slides'
    elif 'docs.google.com/forms' in url_lower:
        return 'Google Form'
    
    # Documents
    elif '.pdf' in url_lower:
        return 'PDF Document'
    elif '.docx' in url_lower or '.doc' in url_lower:
        return 'Word Document'
    elif '.xlsx' in url_lower or '.xls' in url_lower:
        return 'Excel Spreadsheet'
    elif '.pptx' in url_lower or '.ppt' in url_lower:
        return 'PowerPoint Presentation'
    elif '.txt' in url_lower:
        return 'Text File'
    elif '.md' in url_lower or '.markdown' in url_lower:
        return 'Markdown Document'
    
    # Code
    elif 'github.com' in url_lower:
        if '/blob/' in url_lower:
            return 'GitHub File'
        elif '/tree/' in url_lower:
            return 'GitHub Directory'
        else:
            return 'GitHub Repository'
    elif 'gitlab.com' in url_lower:
        return 'GitLab Repository'
    
    # Research
    elif 'arxiv.org' in url_lower:
        return 'arXiv Paper'
    elif 'scholar.google.com' in url_lower:
        return 'Google Scholar'
    elif 'researchgate.net' in url_lower:
        return 'ResearchGate Paper'
    
    # Other platforms
    elif 'wikipedia.org' in url_lower:
        return 'Wikipedia Article'
    elif 'medium.com' in url_lower:
        return 'Medium Article'
    elif 'notion.so' in url_lower:
        return 'Notion Page'
    elif 'dropbox.com' in url_lower:
        return 'Dropbox File'
    elif 'onedrive.live.com' in url_lower:
        return 'OneDrive File'
    
    else:
        return 'Web Page'


def create_v2_markdown_report(md_file, notebook_name, notebook_url, sources_data):
    """Create enhanced V2 markdown report"""
    with open(md_file, 'w') as f:
        f.write("# Source Extraction Report V2\n\n")
        f.write(f"**Notebook:** {notebook_name}\n")
        f.write(f"**URL:** {notebook_url}\n")
        f.write(f"**Extracted:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Total Sources:** {len(sources_data)}\n")
        f.write("**Version:** 2.0 (Enhanced)\n\n")
        f.write("---\n\n")
        
        # Group by type
        by_type = {}
        for source in sources_data:
            stype = source['source_type']
            if stype not in by_type:
                by_type[stype] = []
            by_type[stype].append(source)
        
        # Summary by type
        f.write("## Summary by Type\n\n")
        for stype, sources in sorted(by_type.items(), key=lambda x: len(x[1]), reverse=True):
            f.write(f"- **{stype}:** {len(sources)}\n")
        f.write("\n---\n\n")
        
        # Detailed sources
        for stype, sources in sorted(by_type.items()):
            f.write(f"## {stype} ({len(sources)})\n\n")
            for source in sources:
                f.write(f"### {source['id']}. {source['source_title']}\n\n")
                if source['source_url']:
                    f.write(f"- **URL:** {source['source_url']}\n")
                if source['domain']:
                    f.write(f"- **Domain:** {source['domain']}\n")
                if source['file_extension']:
                    f.write(f"- **Extension:** .{source['file_extension']}\n")
                f.write(f"- **Confidence:** {source['confidence']}\n")
                f.write(f"- **Method:** {source['extraction_method']}\n")
                if source['context'] and len(source['context']) > 10:
                    f.write(f"- **Context:** {source['context'][:200]}...\n")
                f.write("\n")


if __name__ == "__main__":
    # Test with Digital Empire Blueprint
    result = extract_sources_to_csv_v2(
        notebook_url="https://notebooklm.google.com/notebook/b32a64ba-e77d-445c-b301-c7b9bea835b3",
        notebook_name="Digital-Empire-Blueprint-2025"
    )
    
    if result:
        print("\n" + "="*70)
        print("✅ V2 SUCCESS!")
        print("="*70)
        print(f"\nExtracted {result['total_sources']} sources")
        print(f"CSV file: {result['csv']}")
        print(f"Markdown: {result['markdown']}")
        print("\nView CSV:")
        print(f"  cat {result['csv']}")
        print(f"  open {result['csv']}")
        print("\nView in Excel/Numbers:")
        print(f"  open {result['csv']}")
        print("\n" + "="*70)
    else:
        print("\n❌ V2 Extraction failed")
        sys.exit(1)
