import json
import random
import sys
import matplotlib.pyplot as plt
from collections import defaultdict, Counter
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext

Dataset = "sample_100k_lines.json"  # Load dataset file

class Document_Tracker:
    # Main class to analyze document tracking data.    
    # Map continents to the corresponding country codes with ISO 3166-1 alpha-2.
    Country_Continent = {
        # North America
        'US': 'North America', 'CA': 'North America', 'MX': 'North America',
        'GT': 'North America', 'CU': 'North America', 'HT': 'North America',
        'DO': 'North America', 'HN': 'North America', 'NI': 'North America',
        'SV': 'North America', 'CR': 'North America', 'PA': 'North America',
        'JM': 'North America', 'TT': 'North America', 'BS': 'North America',
        'BB': 'North America', 'BZ': 'North America',
        
        # South America
        'BR': 'South America', 'AR': 'South America', 'CO': 'South America',
        'PE': 'South America', 'VE': 'South America', 'CL': 'South America',
        'EC': 'South America', 'BO': 'South America', 'PY': 'South America',
        'UY': 'South America', 'GY': 'South America', 'SR': 'South America',
        'GF': 'South America',
        
        # Europe
        'GB': 'Europe', 'DE': 'Europe', 'FR': 'Europe', 'IT': 'Europe',
        'ES': 'Europe', 'PL': 'Europe', 'NL': 'Europe', 'BE': 'Europe',
        'SE': 'Europe', 'NO': 'Europe', 'DK': 'Europe', 'FI': 'Europe',
        'CH': 'Europe', 'AT': 'Europe', 'PT': 'Europe', 'GR': 'Europe',
        'CZ': 'Europe', 'HU': 'Europe', 'RO': 'Europe', 'IE': 'Europe',
        'SK': 'Europe', 'BG': 'Europe', 'HR': 'Europe', 'SI': 'Europe',
        'LT': 'Europe', 'LV': 'Europe', 'EE': 'Europe', 'LU': 'Europe',
        'MT': 'Europe', 'CY': 'Europe', 'IS': 'Europe', 'AL': 'Europe',
        'RS': 'Europe', 'UA': 'Europe', 'BY': 'Europe', 'MD': 'Europe',
        'BA': 'Europe', 'MK': 'Europe', 'ME': 'Europe', 'RU': 'Europe',
        
        # Asia
        'CN': 'Asia', 'IN': 'Asia', 'JP': 'Asia', 'KR': 'Asia',
        'ID': 'Asia', 'PK': 'Asia', 'BD': 'Asia', 'PH': 'Asia',
        'VN': 'Asia', 'TH': 'Asia', 'MY': 'Asia', 'SG': 'Asia',
        'KH': 'Asia', 'MM': 'Asia', 'LA': 'Asia', 'TW': 'Asia',
        'HK': 'Asia', 'MO': 'Asia', 'NP': 'Asia', 'LK': 'Asia',
        'AF': 'Asia', 'IQ': 'Asia', 'SA': 'Asia', 'AE': 'Asia',
        'IL': 'Asia', 'TR': 'Asia', 'IR': 'Asia', 'SY': 'Asia',
        'JO': 'Asia', 'LB': 'Asia', 'YE': 'Asia', 'OM': 'Asia',
        'KW': 'Asia', 'QA': 'Asia', 'BH': 'Asia', 'AM': 'Asia',
        'AZ': 'Asia', 'GE': 'Asia', 'KZ': 'Asia', 'UZ': 'Asia',
        'MN': 'Asia', 'BT': 'Asia', 'MV': 'Asia',
        
        # Africa
        'ZA': 'Africa', 'EG': 'Africa', 'NG': 'Africa', 'KE': 'Africa',
        'ET': 'Africa', 'GH': 'Africa', 'TZ': 'Africa', 'UG': 'Africa',
        'DZ': 'Africa', 'MA': 'Africa', 'AO': 'Africa', 'SD': 'Africa',
        'MZ': 'Africa', 'CM': 'Africa', 'CI': 'Africa', 'NE': 'Africa',
        'ML': 'Africa', 'BF': 'Africa', 'ZM': 'Africa', 'ZW': 'Africa',
        'SN': 'Africa', 'TN': 'Africa', 'LY': 'Africa', 'RW': 'Africa',
        'SO': 'Africa', 'BJ': 'Africa', 'BI': 'Africa', 'TG': 'Africa',
        'LR': 'Africa', 'MR': 'Africa', 'NA': 'Africa', 'BW': 'Africa',
        'GA': 'Africa', 'GN': 'Africa', 'SL': 'Africa', 'LS': 'Africa',
        
        # Oceania
        'AU': 'Oceania', 'NZ': 'Oceania', 'PG': 'Oceania', 'FJ': 'Oceania',
        'SB': 'Oceania', 'VU': 'Oceania', 'NC': 'Oceania', 'PF': 'Oceania',
        'WS': 'Oceania', 'KI': 'Oceania', 'TO': 'Oceania', 'FM': 'Oceania',
    }
    
    def __init__(self, File_name):    
        # Initializing the Document_Tracker with data.
        self.File_name = File_name
        self.data = []
        self.Load_data()
    
    def Load_data(self):
        # Load JSON data from file.
        try:
            with open(self.File_name, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line:  # Skip empty lines
                        try:
                            entry = json.loads(line)
                            self.data.append(entry)
                        except json.JSONDecodeError as e:
                            print(f"Warning: Skip invalid JSON line: {e}")
            print(f"Successfully loaded {len(self.data)} entries from {self.File_name}")
        except FileNotFoundError:
            print(f"Error: File '{self.File_name}' not found.")
            print(f"Check the existence of file at: {self.File_name}")
            sys.exit(1)
        except Exception as e:
            print(f"Error in data loading: {e}")
            sys.exit(1)
    
# Requirement 2a: Views by country    
    def Country_views(self, Doc_UUID):
        # Histogram of countries to get the viewers for specific document.  
        # to analyze document UUID :Doc_UUID                
        Country_count = Counter()
        for entry in self.data:
            if entry.get('subject_doc_id') == Doc_UUID: 
                country = entry.get('visitor_country')
                if country:  # if country exists then increment the count
                    Country_count[country] += 1
        return dict(Country_count)
    
    def Country_hist(self, Doc_UUID, Generate_Plot=True):
        # for specific document display histogram of countries .    
        print(f"\n{'-'*65}")
        print(f"Requirement 2a: Views by country")
        print(f"Document: {Doc_UUID}")
        print(f"{'-'*65}")
        # Country data
        Country_data = self.Country_views(Doc_UUID)
        if not Country_data:
            print(f" Data not found for : {Doc_UUID}")
            return
        Sorted_countries = sorted(Country_data.items(), key=lambda x: x[1], reverse=True) # Sort by count
        print(f"\nCountry Statistics:")
        print(f"{'Country':<10} {'Views':>10}")
        print(f"{'-'*25}")
        for country, count in Sorted_countries:
            print(f"{country:<10} {count:>10}")
        print(f"\n{'-'*65}")
        print(f"Total countries: {len(Country_data)}")
        print(f"Total views: {sum(Country_data.values())}")
        print(f"{'-'*65}")
        # Generate histogram on request
        if Generate_Plot and Country_data:
            self.Histogram_Plot(
                Sorted_countries,
                title=f'Views for document by country \n{Doc_UUID[:30]}',
                xlabel='Country',
                ylabel='Number of Views',
                color='purple'
            )
    
    def Histogram_Plot(self, data, title, xlabel, ylabel, color='pink'):
        # Create and display a histogram.
        Show_data = data[:15] if len(data) > 15 else data
        Title_suffix = " (Top 15)" if len(data) > 15 else ""
        labels = [item[0] for item in Show_data]
        counts = [item[1] for item in Show_data]
        plt.figure(figsize=(12, 6))
        plt.bar(labels, counts, color=color, edgecolor='black')
        plt.title(title + Title_suffix, fontsize=14, fontweight='bold')
        plt.xlabel(xlabel, fontsize=12)
        plt.ylabel(ylabel, fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.grid(axis='y', alpha=0.2)
        plt.show()

    # Requirement 2b: Views by continent    
    def Continent_views(self, Doc_UUID):
    #  For specific document get histogram of continents with views.
        Continent_count = Counter()
        Country_data = self.Country_views(Doc_UUID)    
        # Group countries into continents
        for country, count in Country_data.items():
            continent = self.Country_Continent.get(country, 'Unknown')
            Continent_count[continent] += count
        return dict(Continent_count)
    
    def Continent_hist(self, Doc_UUID, Generate_Plot=True):
        # Display histogram of continents for a specific document.
        print(f"\n{'-'*65}")
        print(f"Requirement 2b: Views by Continent")
        print(f"Document: {Doc_UUID}")
        print(f"{'-'*65}")
        Continent_data = self.Continent_views(Doc_UUID)
        if not Continent_data:
            print(f"No data found for document: {Doc_UUID}")
            return 
        # Sort by count
        Continent_sort = sorted(Continent_data.items(), key=lambda x: x[1], reverse=True)
        print(f"\nContinent Statistics:")
        print(f"{'Continent':<20} {'Views':>10}")
        print(f"{'-'*30}")
        for continent, count in Continent_sort:
            print(f"{continent:<20} {count:>10}")
        print(f"\n{'-'*65}")
        print(f"Total continents: {len(Continent_data)}")
        print(f"Total views: {sum(Continent_data.values())}")
        print(f"{'-'*65}")
        # Generate histogram on request
        if Generate_Plot and Continent_data:
            self.Histogram_Plot(
                Continent_sort,
                title=f'Views by Continent for Document\n{Doc_UUID[:30]}...',
                xlabel='Continent',
                ylabel='Number of Views',
                color='lightblue'
            )
    
    # Requirement 3a: Views by browser with full user agent string
    def Browser_views(self):
        # histogram of all browser user agent.            
        Browser_count = Counter()
        for entry in self.data:
            User_agent = entry.get('visitor_useragent')
            if User_agent: 
                Browser_count[User_agent] += 1
        return dict(Browser_count)
    
    def Browser_hist(self, Generate_Plot=True, top_n=20):
        #Display histogram of browser user agents.
        print(f"\n{'-'*65}")
        print(f"Requirement 3a: Views by browser with full user agent string")
        print(f"{'-'*65}")
        Browser_data = self.Browser_views()
        if not Browser_data:
            print("Data not found.")
            return
        Sorted_browsers = sorted(Browser_data.items(), key=lambda x: x[1], reverse=True)
        # Print top N results
        print(f"\nTop {top_n} Browser User Agents:")
        print(f"{'Count':>8} | User Agent")
        print(f"{'-'*80}")
        for browser, count in Sorted_browsers[:top_n]:
            Browser_display = browser[:65] + "..." if len(browser) > 65 else browser
            print(f"{count:>8} | {Browser_display}")
        print(f"\n{'-'*65}")
        print(f"Total unique user agents: {len(Browser_data)}")
        print(f"Total views: {sum(Browser_data.values())}")
        print(f"{'-'*65}")
        # If requested generate histogram.
        if Generate_Plot and Browser_data:
            plot_data = [(ua[:35] + "..." if len(ua) > 35 else ua, count) 
                        for ua, count in Sorted_browsers[:top_n]]
            self.Histogram_Plot(
                plot_data,
                title=f'Browser User Agent (Top {top_n})',
                xlabel='User Agent (Truncated)',
                ylabel='Number of Views',
                color='lightgreen'
            )
    # Requirement 3b: Views by Browser with simplified Browser name
    def Extract_browser_name(self, User_agent):
        # From user agent string Extract simplified browser name.
        if not User_agent:
            return "Unknown"
        ua_lower = User_agent.lower()
        # Check for different browsers 
        if 'edg' in ua_lower or 'edge' in ua_lower:
            return "Edge"
        elif 'chrome' in ua_lower:
            return "Chrome"
        elif 'safari' in ua_lower:
            # Safari must be checked after Chrome 
            return "Safari"
        elif 'firefox' in ua_lower:
            return "Firefox"
        elif 'opera' in ua_lower or 'opr' in ua_lower:
            return "Opera"
        elif 'msie' in ua_lower or 'trident' in ua_lower:
            return "Internet Explorer"
        elif 'mozilla' in ua_lower:
            return "Mozilla"
        else:
            return "Other"
    
    def Browser_simplified_views(self):    
        # Generate histogram of simplified browser names.
        # To extract main browser name processes full user agent strings.
        Browser_count = Counter()
        # Process all user agent strings
        for entry in self.data:
            User_agent = entry.get('visitor_useragent')
            Browser_name = self.Extract_browser_name(User_agent)
            Browser_count[Browser_name] += 1
        return dict(Browser_count)
    
    def Browser_simplified_hist(self, Generate_Plot=True):
       # Histogram of simplified browser names.
        print(f"\n{'-'*65}")
        print(f"Requirement 3b: Views by browser with simplified names.")
        print(f"{'-'*65}")
        Browser_data = self.Browser_simplified_views()
        if not Browser_data:
            print("No data found.")
            return
        Sorted_browsers = sorted(Browser_data.items(), key=lambda x: x[1], reverse=True)
        print(f"\nBrowser Statistics:")
        print(f"{'Browser':<20} {'Views':>10}")
        print(f"{'-'*32}")
        for browser, count in Sorted_browsers:
            print(f"{browser:<20} {count:>10}")
        print(f"\n{'-'*65}")
        print(f"Total browsers: {len(Browser_data)}")
        print(f"Total views: {sum(Browser_data.values())}")
        print(f"{'-'*65}")
        # If requested generate histogram.
        if Generate_Plot and Browser_data:
            self.Histogram_Plot(
                Sorted_browsers,
                title='Views by Browser (Simplified)',
                xlabel='Browser',
                ylabel='Number of Views',
                color='mediumpurple'
            )
    
    # Requirement 4: Reader Profiles (Top 10 Readers by Time)
    def Reader_profile(self):
        # For each visitor calculate total reading time 
        reader_times = defaultdict(int)
        # For each visitor sum up read times 
        for entry in self.data:
            visitor_uuid = entry.get('visitor_uuid')
            read_time = entry.get('event_readtime', 0)
            if visitor_uuid and read_time:
                reader_times[visitor_uuid] += read_time
        return dict(reader_times)
    
    def Top_reader(self, top_n=10):
        #Display top N readers based on total reading time.
        print(f"\n{'-'*65}")
        print(f"Requirement 4: Top {top_n}readers by total reading time")
        print(f"{'-'*65}")
        Reader_data = self.Reader_profile()
        if not Reader_data:
            print("No reader data found.")
            return
        Sorted_readers = sorted(Reader_data.items(), key=lambda x: x[1], reverse=True)
        print(f"\n{'Rank':<6} {'Visitor UUID':<42} {'Total Time (ms)':>15} {'Time (min)':>12}")
        print(f"{'-'*70}")
        for rank, (visitor_uuid, total_time) in enumerate(Sorted_readers[:top_n], 1):
            Time_min = total_time / 60000  # milliseconds to minutes
            print(f"{rank:<6} {visitor_uuid:<42} {total_time:>15,} {Time_min:>12.3f}")
        print(f"\n{'-'*65}")
        print(f"Total unique readers: {len(Reader_data)}")
        total_time = sum(Reader_data.values())
        print(f"Total reading time: {total_time:,} ms ({total_time/60000:.3f} minutes)")
        print(f"Average time per reader: {total_time/len(Reader_data):.3f} ms")
        print(f"{'-'*65}")

    # Requirement 5: "Also Likes" Functionality.
    def Visitors_for_document(self, Doc_UUID):
        # Get the visitor UUIDs of those who have read a specific document.
        visitors = set()
        for entry in self.data:
            if entry.get('subject_doc_id') == Doc_UUID:
                visitor_uuid = entry.get('visitor_uuid')
                if visitor_uuid:
                    visitors.add(visitor_uuid)
        return visitors
    
    # Task 5b: Get all documents read by a visitor.
    def Document_for_visitor(self, visitor_uuid):
        # Get all document UUIDs which have been read by a specific visitor.
        documents = set()
        for entry in self.data:
            if entry.get('visitor_uuid') == visitor_uuid:
                Doc_UUID = entry.get('subject_doc_id')
                if Doc_UUID:
                    documents.add(Doc_UUID)
        return documents
    
    # Task 5c: Also likes function with custom sorting.
    def Also_likes_retrieve(self, Doc_UUID, visitor_uuid=None, sort_function=None):
        # Get documents that readers of the specified document also like.
        # Implementation of the "also likes" functionality :
        #1. To find all visitors who read the input document
        #2. To find all other documents those visitors read
        #3. By counting the number of visitors that read each of those documents
        #4. Sorting with sort function
        if visitor_uuid:
            # If any visitor is provided then use that visitor
            visitors = {visitor_uuid} if visitor_uuid in self.Visitors_for_document(Doc_UUID) else set()
        else:
            visitors = self.Visitors_for_document(Doc_UUID)
        if not visitors:
            return []
        Also_liked_doc = Counter()
        for visitor in visitors:
            docs = self.Document_for_visitor(visitor)
            for doc in docs:
                # To avoid the entry of original document
                if doc != Doc_UUID:
                    Also_liked_doc[doc] += 1
        result = list(Also_liked_doc.items())
        if sort_function:
            result = sort_function(result)
        else:
            result = sorted(result, key=lambda x: x[1], reverse=True)
        return result
    
    # Task 5d: Display also likes with sorting on default with reader count
    def Show_Also_likes(self, Doc_UUID, visitor_uuid=None, top_n=10):
        # Display "also likes" documents sorted by number of readers.   
        print(f"\n{'-'*65}")
        print(f"Requirement 5d: Also Likes Functionality")
        print(f"Document: {Doc_UUID[:45]}")
        if visitor_uuid:
            print(f"Visitor: {visitor_uuid[:45]}")
        print(f"{'-'*65}")
        # With reader count define sorting function with sort 
        def sort_by_reader_count(doc_list):
            return sorted(doc_list, key=lambda x: x[1], reverse=True)
        # Get also likes data
        also_likes = self.Also_likes_retrieve(Doc_UUID, visitor_uuid, sort_by_reader_count)
        if not also_likes:
            print("\n No documents found.")
            print(" This could mean:")
            print("-No other documents have been read by the readers.")
            print("-Only one reader available for the document")
            return also_likes
        print(f"\nTop {top_n} 'Also likes' documents:")
        print(f"{'Rank':<6} {'Document UUID':<47} {'Readers':>8}")
        print(f"{'-'*65}")
        for rank, (liked_doc, reader_count) in enumerate(also_likes[:top_n], 1):
            print(f"{rank:<6} {liked_doc:<47} {reader_count:>8}")
        print(f"\n{'-'*65}")
        print(f"'Also likes' documents: {len(also_likes)}")
        print(f"{'-'*65}")
        return also_likes[:top_n]
    
    # Requirement 6: "Also Likes" graph visualization    
    def Also_likes_graph(self, Doc_UUID, visitor_uuid=None, top_n=10, output_file="also_likes.dot"):
        # Generate also-likes relationship with DOT format graph.
        # Graph includes: Input document, Input visitor, visitors who read the document, "Also likes" documents,
        # Arrows from documents read  to it's visitors.
        print(f"\n{'-'*65}")
        print(f"Requirement 6: Generating Also Likes graph")
        print(f"{'-'*65}")
        also_likes = self.Also_likes_retrieve(Doc_UUID, visitor_uuid)[:top_n]
        if not also_likes:
            print("No also likes data available for visualization.")
            return
        All_visitors = self.Visitors_for_document(Doc_UUID)
        also_likes_docs = {doc for doc, _ in also_likes}
        # To find the visitors which connect these documents
        connecting_visitors = set()
        visitor_to_docs = {}  # Track which docs each visitor read
        for visitor in All_visitors:
            Document_read = self.Document_for_visitor(visitor)
            # To check if the visitor have read any of the also-likes documents
            Relevant_doc = Document_read.intersection(also_likes_docs)
            if Relevant_doc:
                connecting_visitors.add(visitor)
                visitor_to_docs[visitor] = Relevant_doc

        # Shorten UUIDs to last 4 characters with helper function 
        def Shorten_uuid(uuid):
            return uuid[-4:] if uuid and len(uuid) >= 4 else uuid
        # DOT file creation
        dot_content = []
        dot_content.append("digraph AlsoLikes {")
        dot_content.append("    rankdir=LR;")  # Left to right 
        dot_content.append("    node [shape=box];")
        dot_content.append("")
        # Sub graph for readers
        dot_content.append("    subgraph cluster_readers {")
        dot_content.append('        label="Readers";')
        dot_content.append("        style=filled;")
        dot_content.append("        color=grey;")
        dot_content.append("")
        # Visitor nodes
        for visitor in connecting_visitors:
            short_id = Shorten_uuid(visitor)
            # If provided highlight the input visitor 
            if visitor_uuid and visitor == visitor_uuid:
                dot_content.append(f'        "{short_id}" [style=filled, fillcolor=lightgreen];')
            else:
                dot_content.append(f'        "{short_id}" [style=filled, fillcolor=lightblue];')
        dot_content.append("    }")
        dot_content.append("")
        # Sub graph for documents
        dot_content.append("    subgraph cluster_documents {")
        dot_content.append('        label="Documents";')
        dot_content.append("        style=filled;")
        dot_content.append("        color=lightblue ;")
        dot_content.append("")
        # Input document highlighted
        short_doc = Shorten_uuid(Doc_UUID)
        dot_content.append(f'        "{short_doc}" [style=filled, fillcolor=green];')
        # also-likes documents
        for liked_doc, _ in also_likes:
            short_liked = Shorten_uuid(liked_doc)
            dot_content.append(f'        "{short_liked}" [style=filled, fillcolor=lightyellow];')
        dot_content.append("    }")
        dot_content.append("")
        # Visitor to document relationships edges
        dot_content.append("    // Has-read relationships")
        # Visitors to input document edges
        for visitor in All_visitors:
            short_vis = Shorten_uuid(visitor)
            dot_content.append(f'    "{short_vis}" -> "{short_doc}";')
        # Visitors to also-likes documents edges 
        for visitor, docs in visitor_to_docs.items():
            short_vis = Shorten_uuid(visitor)
            for doc in docs:
                short_d = Shorten_uuid(doc)
                dot_content.append(f'    "{short_vis}" -> "{short_d}";')
        dot_content.append("}")
        # Write to file
        try:
            with open(output_file, 'w') as f:
                f.write('\n'.join(dot_content))
            print(f"\n Graph saved to: {output_file}")
            print(f"\nTo visualize the graph run:")
            print(f"  dot -Tps -o {output_file[:-4]}.ps {output_file}")
            print(f"  evince {output_file[:-4]}.ps")
            print(f"\nOr convert to PDF:")
            print(f"  dot -Tpdf -o {output_file[:-4]}.pdf {output_file}")
            print(f"\nOr convert to PNG:")
            print(f"  dot -Tpng -o {output_file[:-4]}.png {output_file}")
            print(f"\n{'-'*65}")
            print(f"Graph Statistics:")
            print(f" Input document: {short_doc} (light blue)")
            if visitor_uuid:
                print(f" Input visitor: {Shorten_uuid(visitor_uuid)} (light green)")
            print(f" Connected visitors: {len(connecting_visitors)} (light blue)")
            print(f" Also-likes documents: {len(also_likes)} (pink)")
            print(f"{'-'*65}")   
        except Exception as e:
            print(f"Error writing DOT file: {e}")

    def Also_likes_with_graph(self, Doc_UUID, visitor_uuid=None, top_n=10):
        # Generate graph and display information of also-likes.
        # Combines Task 5d and Task 6.
        # Display also-likes 
        self.Show_Also_likes(Doc_UUID, visitor_uuid, top_n)
        # Graph
        self.Also_likes_graph(Doc_UUID, visitor_uuid, top_n)

# Requirement 7: GUI Implementation with Tkinter
class Document_tracker_GUI:
    # GUI application for document tracker analysis.    
    def __init__(self, root):
        # GUI initialization.
        self.root = root
        self.root.title("Document Tracker Analysis")
        self.root.geometry("949x749")
        self.tracker = None    
        self.Widget_creation()
    def Widget_creation(self):
        # GUI widgets creation.
        title_label = tk.Label(
            self.root,
            text="Document Tracker Data Analysis",
            font=("Arial", 18, "bold"),
            bg="lightgreen",
            pady=15
        )
        title_label.pack(fill=tk.X)    
        # File selection frame
        file_frame = ttk.LabelFrame(self.root, text="Data File", padding=10)
        file_frame.pack(fill=tk.X, padx=10, pady=5)
        self.file_path_var = tk.StringVar(value=Dataset)
        ttk.Entry(file_frame, textvariable=self.file_path_var, width=70).pack(side=tk.LEFT, padx=5)
        ttk.Button(file_frame, text="Browse", command=self.Browse_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(file_frame, text="Load Data", command=self.Load_data, style="Accent.TButton").pack(side=tk.LEFT, padx=5)
        # Input parameters frame
        input_frame = ttk.LabelFrame(self.root, text="Input Parameters", padding=10)
        input_frame.pack(fill=tk.X, padx=10, pady=5)
        # Document UUID
        ttk.Label(input_frame, text="Document UUID:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.doc_uuid_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.doc_uuid_var, width=55).grid(row=0, column=1, padx=5, pady=5)
        # Visitor UUID
        ttk.Label(input_frame, text="Visitor UUID (optional):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.visitor_uuid_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.visitor_uuid_var, width=55).grid(row=1, column=1, padx=5, pady=5)
        # Buttons Frame
        buttons_frame = ttk.LabelFrame(self.root, text="Analysis Tasks", padding=10)
        buttons_frame.pack(fill=tk.X, padx=10, pady=5)
        # Buttons for each task that is organized in grid
        ttk.Button(buttons_frame, text="Task 2a: Views by Country", 
                  command=self.Task_2a, width=29).grid(row=0, column=0, padx=5, pady=5, sticky=tk.EW)
        ttk.Button(buttons_frame, text="Task 2b: Views by Continent", 
                  command=self.Task_2b, width=29).grid(row=0, column=1, padx=5, pady=5, sticky=tk.EW)
        ttk.Button(buttons_frame, text="Task 3a: Full Browser ", 
                  command=self.Task_3a, width=29).grid(row=1, column=0, padx=5, pady=5, sticky=tk.EW)
        ttk.Button(buttons_frame, text="Task 3b: Simplified Browser ", 
                  command=self.Task_3b, width=29).grid(row=1, column=1, padx=5, pady=5, sticky=tk.EW)
        ttk.Button(buttons_frame, text="Task 4: Top Readers", 
                  command=self.Task_4, width=29).grid(row=2, column=0, padx=5, pady=5, sticky=tk.EW)
        ttk.Button(buttons_frame, text="Task 5d: Also Likes", 
                  command=self.Task_5d, width=29).grid(row=2, column=1, padx=5, pady=5, sticky=tk.EW)
        ttk.Button(buttons_frame, text="Task 6: Also Likes Graph", 
                  command=self.Task_6, width=63).grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky=tk.EW)
        buttons_frame.columnconfigure(0, weight=1)
        buttons_frame.columnconfigure(1, weight=1)
        # Output Frame
        output_frame = ttk.LabelFrame(self.root, text="Output", padding=10)
        output_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.output_text = scrolledtext.ScrolledText(output_frame, height=22, width=110, font=("Courier", 9))
        self.output_text.pack(fill=tk.BOTH, expand=True)
        # Status Bar
        self.status_var = tk.StringVar(value="Ready. Please load data file.")
        status_bar = tk.Label(self.root, textvariable=self.status_var, 
                             relief=tk.SUNKEN, anchor=tk.W, bg="lightgray")
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)

    def Browse_file(self):
        # To select the JSON file open file dialog 
        File_name = filedialog.askopenfilename(
            title="Select JSON Data File",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialdir="data"
        )
        if File_name:
            self.file_path_var.set(File_name)

    def Load_data(self):
        # To load data from selected file.
        File_name = self.file_path_var.get()
        try:
            self.tracker = Document_Tracker(File_name)
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(tk.END, f" Successfully loaded {len(self.tracker.data)} entries\n")
            self.output_text.insert(tk.END, f" File: {File_name}\n\n")
            # Sample UUIDs
            if self.tracker.data:
                Random_record = random.choice(self.tracker.data)
                Sample_doc = Random_record['subject_doc_id']
                Sample_visitor = Random_record['visitor_uuid']
                self.output_text.insert(tk.END, f"Sample Document UUID:\n  {Sample_doc}\n\n")
                self.output_text.insert(tk.END, f"Sample Visitor UUID:\n  {Sample_visitor}\n\n")
                self.output_text.insert(tk.END, f"Tip: You can use these UUIDs for testing tasks 2a, 2b, 5d, and 6\n")
                # first document UUID is auto filled
                self.doc_uuid_var.set(Sample_doc)
                self.visitor_uuid_var.set(Sample_visitor)
            self.status_var.set(f"Loaded {len(self.tracker.data)} entries successfully")
            messagebox.showinfo("Success", f"Successfully loaded {len(self.tracker.data)} entries")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data:\n{e}")
            self.status_var.set("Error loading data")
    
    def Check_track(self):
        # To check if data is loaded.
        if not self.tracker:
            messagebox.showwarning("No Data", " Using the 'Load Data' button load data the file first")
            return False
        return True
    
    def Task_2a(self):
        # Execute Task 2a: Views by Country.
        if not self.Check_track():
            return
        Doc_UUID = self.doc_uuid_var.get().strip()
        if not Doc_UUID:
            messagebox.showwarning("Input Required", "Please enter a document UUID")
            return
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, " Task 2a: Views by Country\n\n")
        Country_data = self.tracker.Country_views(Doc_UUID)
        if not Country_data:
            self.output_text.insert(tk.END, f"No data available for document:\n  {Doc_UUID}\n")
            return
        Sorted_countries = sorted(Country_data.items(), key=lambda x: x[1], reverse=True)
        for country, count in Sorted_countries[:25]:  # Show top 25
            self.output_text.insert(tk.END, f"  {country}: {count}\n")
        self.output_text.insert(tk.END, f"\nTotal countries: {len(Country_data)}\n")
        self.output_text.insert(tk.END, f"Total views: {sum(Country_data.values())}\n")
        self.tracker.Country_hist(Doc_UUID, Generate_Plot=True)
        self.status_var.set("Task 2a done")
    
    def Task_2b(self):
        #Task 2b: Views by Continent.
        if not self.Check_track():
            return
        Doc_UUID = self.doc_uuid_var.get().strip()
        if not Doc_UUID:
            messagebox.showwarning("Input Required", "Please enter a Document UUID")
            return
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "Task 2b: Views by continent\n\n")
        Continent_data = self.tracker.Continent_views(Doc_UUID)
        if not Continent_data:
            self.output_text.insert(tk.END, f"No data found for document:\n  {Doc_UUID}\n")
            return
        Continent_sort = sorted(Continent_data.items(), key=lambda x: x[1], reverse=True)
        for continent, count in Continent_sort:
            self.output_text.insert(tk.END, f"  {continent}: {count}\n")
        self.output_text.insert(tk.END, f"\nTotal continents: {len(Continent_data)}\n")
        self.output_text.insert(tk.END, f"Total views: {sum(Continent_data.values())}\n")
        self.tracker.Continent_hist(Doc_UUID, Generate_Plot=True)
        self.status_var.set(" Task 2b done")

    def Task_3a(self):
        # Task 3a: Full browser analysis .
        if not self.Check_track():
            return
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "Task 3a: Views by browser (Full)\n\n")
        Browser_data = self.tracker.Browser_views()
        Sorted_browsers = sorted(Browser_data.items(), key=lambda x: x[1], reverse=True)
        for browser, count in Sorted_browsers[:20]:  # Top 20
            Browser_display = browser[:70] + "..." if len(browser) > 70 else browser
            self.output_text.insert(tk.END, f"  {count}: {Browser_display}\n")
        self.output_text.insert(tk.END, f"\nTotal unique user agents: {len(Browser_data)}\n")
        self.output_text.insert(tk.END, f"Total views: {sum(Browser_data.values())}\n")
        self.tracker.Browser_hist(Generate_Plot=True)
        self.status_var.set("Task 3a done")
    
    def Task_3b(self):
        # Task 3b: Simplified browser analysis .
        if not self.Check_track():
            return
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "Task 3b: Views by browser (Simplified)\n\n")
        Browser_data = self.tracker.Browser_simplified_views()
        Sorted_browsers = sorted(Browser_data.items(), key=lambda x: x[1], reverse=True)
        for browser, count in Sorted_browsers:
            self.output_text.insert(tk.END, f"  {browser}: {count}\n")
        self.output_text.insert(tk.END, f"\nTotal browsers: {len(Browser_data)}\n")
        self.output_text.insert(tk.END, f"Total views: {sum(Browser_data.values())}\n")
        self.tracker.Browser_simplified_hist(Generate_Plot=True)
        self.status_var.set("Task 3b done")
    
    def Task_4(self):
        # Execute Task 4: Top Readers.
        if not self.Check_track():
            return
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "Task 4: Top 10 Readers\n\n")
        Reader_data = self.tracker.Reader_profile()
        Sorted_readers = sorted(Reader_data.items(), key=lambda x: x[1], reverse=True)
        self.output_text.insert(tk.END, f"{'Rank':<6} {'Visitor UUID':<42} {'Time (min)':>12}\n")
        self.output_text.insert(tk.END, "-"*65 + "\n")
        for rank, (visitor, time_ms) in enumerate(Sorted_readers[:10], 1):
            time_min = time_ms / 60000
            self.output_text.insert(tk.END, f"{rank:<6} {visitor:<42} {time_min:>12.2f}\n")
        self.output_text.insert(tk.END, f"\nTotal readers: {len(Reader_data)}\n")
        self.status_var.set("Task 4 done")
    
    def Task_5d(self):
        # Task 5d: Also Likes.
        if not self.Check_track():
            return
        Doc_UUID = self.doc_uuid_var.get().strip()
        if not Doc_UUID:
            messagebox.showwarning("Input Required", "Please enter a Document UUID")
            return
        visitor_uuid = self.visitor_uuid_var.get().strip() or None
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "Task 5d: Also Likes\n\n")
        also_likes = self.tracker.Also_likes_retrieve(Doc_UUID, visitor_uuid)
        if not also_likes:
            self.output_text.insert(tk.END, "No also-likes documents found\n")
            return
        self.output_text.insert(tk.END, f"{'Rank':<6} {'Document UUID':<47} {'Readers':>10}\n")
        self.output_text.insert(tk.END, "="*67 + "\n")
        for rank, (liked_doc, readers) in enumerate(also_likes[:10], 1):
            self.output_text.insert(tk.END, f"{rank:<6} {liked_doc:<47} {readers:>10}\n")
        self.output_text.insert(tk.END, f"\nTotal also-likes documents: {len(also_likes)}\n")
        self.status_var.set("Task 5d done")
    
    def Task_6(self):
        # Task 6: Also Likes Graph.
        if not self.Check_track():
            return
        Doc_UUID = self.doc_uuid_var.get().strip()
        if not Doc_UUID:
            messagebox.showwarning("Input Required", "Please enter a Document UUID")
            return
        visitor_uuid = self.visitor_uuid_var.get().strip() or None
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "Task 6: Also Likes Graph \n\n")
        output_file = "also_likes.dot"
        self.tracker.Also_likes_graph(Doc_UUID, visitor_uuid, top_n=7, output_file=output_file)
        self.output_text.insert(tk.END, f"Graph generated: {output_file}\n\n")
        self.output_text.insert(tk.END, "To visualize, run in terminal:\n")
        self.output_text.insert(tk.END, f"  dot -Tpdf -o also_likes.pdf {output_file}\n\n")
        self.output_text.insert(tk.END, "Or:\n")
        self.output_text.insert(tk.END, f"  dot -Tpng -o also_likes.png {output_file}\n")
        messagebox.showinfo("Graph Generated", 
                           f"Graph saved to {output_file}\n\n"
                           f"Run this command to visualize:\n"
                           f"dot -Tpdf -o also_likes.pdf {output_file}")
        self.status_var.set("Task 6 completed - Graph generated")

def GUI_launch():
    # Launch the GUI application.
    root = tk.Tk()
    app = Document_tracker_GUI(root)
    root.mainloop()

# Requirement 8: Command line Interface
def Argument_parse(): 
    # Parse command-line arguments.
    #Format: python F21_SC_CW2_Group20.py -f <file> -t <task> [-d <Doc_UUID>] [-u <user_uuid>]
    import argparse
    Parser = argparse.ArgumentParser(
        description='Document Tracker Analysis',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
  # Launch GUI (no arguments)
   python F21_SC_CW2_Group20.py
  # Task 2a: Views by country
   python F21_SC_CW2_Group20.py -f sample_100k_lines.json -t 2a -d 140213114820-000000008c9541ae3d151b40f8a7c2c8
  # Task 2b: Views by continent
   python F21_SC_CW2_Group20.py -f data/issuu_sample.json -t 2b -d 140213114820-000000008c9541ae3d151b40f8a7c2c8
  # Task 3a: Full Browser analysis 
   python F21_SC_CW2_Group20.py -f data/issuu_sample.json -t 3a -d 140213114820-000000008c9541ae3d151b40f8a7c2c8
  # Task 3b: Simplified Browser analysis 
   python F21_SC_CW2_Group20.py -f data/issuu_sample.json -t 3b -d 140213114820-000000008c9541ae3d151b40f8a7c2c8
  # Task 4: Top readers
   python F21_SC_CW2_Group20.py -f data/issuu_sample.json -t 4 -d 140213114820-000000008c9541ae3d151b40f8a7c2c8
  # Task 5d: Also likes
   python F21_SC_CW2_Group20.py -f data/issuu_sample.json -t 5d -d 140213114820-000000008c9541ae3d151b40f8a7c2c8
  # Task 6: Generate graph
   python F21_SC_CW2_Group20.py -f data/issuu_sample.json -t 6 -d 140213114820-000000008c9541ae3d151b40f8a7c2c8
  # Task 7: Launch GUI
   python F21_SC_CW2_Group20.py -f data/issuu_sample.json -t 7  -d 140213114820-000000008c9541ae3d151b40f8a7c2c8 """ 
    )
    Parser.add_argument('-f', '--file', dest='file_name',
                       help='JSON data file path')
    Parser.add_argument('-d', '--doc', dest='Doc_UUID',
                       help='Document UUID')
    Parser.add_argument('-u', '--user', dest='user_uuid',
                       help='User/Visitor UUID (optional)')
    Parser.add_argument('-t', '--task', dest='task_id',
                       choices=['2a', '2b', '3a', '3b', '4', '5d', '6', '7'],
                       help='Task ID to execute (2a, 2b, 3a, 3b, 4, 5d, 6, 7)')
    return Parser.parse_args()


def Command_line_task(tracker, task_id, Doc_UUID=None, user_uuid=None):
    # Specific task execution with from command line.
    print(f"\n{'-'*65}")
    print(f"Executing task {task_id}")
    print(f"{'-'*65}\n")
    if task_id == '2a':
        # Task 2a: Views by country
        if not Doc_UUID:
            print(" Error: Document UUID required for task 2a")
            print("  Usage: python F21_SC_CW2_Group20.py -f <file> -t 2a -d <Doc_UUID>")
            sys.exit(1)
        tracker.Country_hist(Doc_UUID, Generate_Plot=False)
    elif task_id == '2b':
        # Task 2b: Views by continent
        if not Doc_UUID:
            print("Error: Document UUID required for task 2b")
            print("  Usage: python F21_SC_CW2_Group20.py -f <file> -t 2b -d <Doc_UUID>")
            sys.exit(1)
        tracker.Continent_hist(Doc_UUID, Generate_Plot=False)
    elif task_id == '3a':
        # Task 3a: full Browser 
        tracker.Browser_hist(Generate_Plot=False)
    elif task_id == '3b':
        # Task 3b: simplified Browser 
        tracker.Browser_simplified_hist(Generate_Plot=False)
    elif task_id == '4':
        # Task 4: Top readers
        tracker.Top_reader()
    elif task_id == '5d':
        # Task 5d: Also likes
        if not Doc_UUID:
            print("Error: Document UUID needed for task 5d")
            print("  Usage: python F21_SC_CW2_Group20.py -f <file> -t 5d -d <Doc_UUID> [-u <user_uuid>]")
            sys.exit(1)
        tracker.Show_Also_likes(Doc_UUID, user_uuid)
    elif task_id == '6':
        # Task 6: Also likes graph
        if not Doc_UUID:
            print("Error: Document UUID needed for task 6")
            print("  Usage: python F21_SC_CW2_Group20.py -f <file> -t 6 -d <Doc_UUID> [-u <user_uuid>]")
            sys.exit(1)
        tracker.Also_likes_with_graph(Doc_UUID, user_uuid)
    elif task_id == '7':
        # Task 7: Launch GUI
        print("Launching GUI....")
        GUI_launch()

def cw2():
    # Main function - both GUI and command line modes handling.
    # Parse command line arguments
    args = Argument_parse()
    # Launch GUI if no arguments provided.
    if not args.file_name and not args.task_id:
        print("-"*65)
        print("Launching GUI mode")
        print("-"*65)
        print("\nNo command line arguments provided.")
        print("Launching GUI interface....\n")
        print("For command line usage, run:")
        print("  python F21_SC_CW2_Group20.py --help")
        print()
        GUI_launch()
        return
    # Command line mode validation
    if not args.file_name:
        print("Error: File name required in command line mode")
        print("\nUsage: python F21_SC_CW2_Group20.py -f <file> -t <task> [-d <Doc_UUID>] [-u <user_uuid>]")
        print("Or run without arguments to launch GUI")
        print("\nFor help: python F21_SC_CW2_Group20.py --help")
        sys.exit(1)
    if not args.task_id:
        print("Error: Task ID required in command line mode")
        print("\nAvailable tasks: 2a, 2b, 3a, 3b, 4, 5d, 6, 7")
        print("\nUsage: python F21_SC_CW2_Group20.py -f <file> -t <task> [-d <Doc_UUID>] [-u <user_uuid>]")
        print("For help: python F21_SC_CW2_Group20.py --help")
        sys.exit(1)
    # Load data
    print("-"*65)
    print(f"Command line")
    print("-"*65)
    print()
    tracker = Document_Tracker(args.file_name)
    # Execute requested task
    Command_line_task(tracker, args.task_id, args.Doc_UUID, args.user_uuid)


if __name__ == "__main__":
    cw2()
