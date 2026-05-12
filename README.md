# Document Tracking Data Analytics Application

## Overview
This project develops a data analytics application to analyse and visualize document tracking data. The system processes JSON-formatted datasets containing anonymized usage statistics such as viewer locations, browser details, reading times, and document relationships.

The application supports both Command Line Interface (CLI) and Graphical User Interface (GUI) modes, enabling flexible interaction for analytical and visualization tasks.

---

# Features

## Data Processing
- Process large JSON datasets
- Handle datasets ranging from 100k to 3M lines
- Streaming JSON parsing for efficient loading

## Analytical Features
- Views by Country Histogram
- Views by Continent Histogram
- Full Browser Analysis
- Simplified Browser Analysis
- Top Reader Profiles
- Also-Likes Document Recommendations
- Graph Visualization of Document Relationships

## Interfaces
- Graphical User Interface (GUI)
- Command Line Interface (CLI)

---

# Technologies Used

- Python 3.8+
- Tkinter
- Matplotlib
- Graphviz
- JSON
- argparse
- collections (Counter, defaultdict)

---

# System Architecture

The application follows a modular architecture with clear separation between:
- Data processing logic
- Visualization components
- User interface management

### Core Components
- `Document_Tracker` → Core analytics engine
- `Document_tracker_GUI` → GUI management
- CLI module → Command-line execution

---

# Key Functionalities

## 1. Geographical Analysis
Analyse document views by:
- Country
- Continent

Visualizations are generated using histograms.

---

## 2. Browser Usage Analysis

### Full Browser Analysis
Displays detailed user-agent information.

### Simplified Browser Analysis
Groups browsers into major categories such as:
- Chrome
- Firefox
- Safari
- Edge

---

## 3. Reader Profiling
Identifies the top readers based on total reading time.

---

## 4. Also-Likes Recommendation System
Implements document relationship analysis by:
- Identifying shared readers
- Recommending related documents
- Ranking document relationships

---

## 5. Graph Visualization
Generates graph visualizations of document-reader relationships using Graphviz.

Output graphs are exported as:
```bash
.dot
```

---

# Project Structure

```bash
├── F21_SC_CW2_Group20.py
├── cw2.py
├── data/
│   └── sample.json
├── graphs/
│   └── output.dot
├── screenshots/
├── README.md
```

---

# Installation

## Install Required Libraries

```bash
pip install matplotlib graphviz
```

---

# Running the Application

# GUI Mode

```bash
python cw2.py
```

---

# CLI Mode

```bash
python F21_SC_CW2_Group20.py -u USER_UUID -d DOC_UUID -t TASK_ID -f FILE_NAME
```

---

# CLI Parameters

| Parameter | Description |
|---|---|
| `-u`, `--user` | Visitor UUID |
| `-d`, `--doc` | Document UUID |
| `-t`, `--task` | Task ID |
| `-f`, `--file` | JSON dataset path |

---

# Supported Tasks

| Task ID | Description |
|---|---|
| 2a | Views by Country |
| 2b | Views by Continent |
| 3a | Full Browser Analysis |
| 3b | Simplified Browser Analysis |
| 4 | Top Reader Profiles |
| 5d | Also-Likes Recommendations |
| 6 | Also-Likes Graph Visualization |

---

# Example CLI Command

```bash
python F21_SC_CW2_Group20.py -f data.json -t 2a -d DOCUMENT_UUID
```

---

# Sample Dataset Entry

```json
{
  "visitor_uuid": "0431ad15cab9de50",
  "visitor_useragent": "Mozilla/5.0 Chrome/33.0",
  "visitor_country": "BR",
  "event_type": "pagereadtime",
  "event_readtime": 19605
}
```

---

# Design Considerations

## Performance Optimization
- Counter and defaultdict for fast aggregation
- Set operations for relationship mapping
- Streaming JSON parsing
- Efficient histogram rendering

## Usability
- Dual GUI and CLI support
- Auto-filled sample UUIDs
- Real-time feedback and status updates
- Comprehensive error handling

## Extensibility
- Modular function design
- Easy addition of new analytical tasks
- Generic “also-likes” implementation

---

# Testing

The application was tested extensively across:
- GUI functionality
- CLI functionality
- Large dataset handling
- Error handling
- Sequential task execution

### Test Results
- 100% functional test cases passed
- Stable performance across Windows and macOS
- Successfully handled datasets up to 400k lines efficiently

---

# Limitations

- Large datasets beyond 500k records may increase memory usage
- Also-likes algorithm has scalability limitations
- Single-threaded execution affects responsiveness on extremely large datasets
- Graphviz dependency required for graph generation

---

# Future Improvements

Possible future enhancements include:
- SQLite database integration
- Parallel processing
- Asynchronous task execution
- Advanced browser detection libraries
- Web-based frontend interface
- Improved scalability for enterprise datasets

---

# References

1. Python Documentation  
2. Graphviz Documentation  
3. Tkinter Documentation  
4. ISO 3166-1 Country Codes  
5. Matplotlib Documentation  

