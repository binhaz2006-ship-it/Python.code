# Copilot Instructions for Python Algorithm & Data Analysis Collection

## Project Overview
This is a **multi-purpose Python learning/utility collection** containing algorithm implementations, data analysis scripts, web scraping tools, and image processing utilities. Each file is independent with different dependencies and use cases. No unified architecture exists—treat each module separately.

## File Categories & Patterns

### 1. **Graph Algorithms** (`PrimMST.py`, `ThuattoanKruskal.py`)
- **Pattern**: Implement Minimum Spanning Tree (MST) algorithms
- **Data Structure**: Graph represented as adjacency list (dict of nodes → list of (weight, neighbor) tuples)
- **Return Format**: `(mst_edges, total_weight)` tuple - edges as `(u, v, weight)` and numeric sum
- **Key Detail**: Both check graph connectivity; return empty list if disconnected
- **Example**: `PrimMST.py` uses `heapq` for min-heap; `ThuattoanKruskal.py` uses Union-Find with path compression
- **Language Note**: Output messages use Vietnamese (e.g., "Đồ thị không liên thông")

### 2. **Data Analysis & Visualization** (`web scraper.py`, `nhập liệu data.py`, `chỉnh ảnh màu.py`)
- **Pattern**: CSV/Excel input → pandas DataFrame → matplotlib/seaborn visualization
- **Common Steps**: 
  - Read data: `pd.read_csv()` or `pd.read_excel()` (check encoding for Vietnamese text)
  - Transform: Map values (`df['col'].map()`), rank (`rank(ascending=False)`), sort (`sort_values()`)
  - Plot: Use `sns.countplot()`, `sns.kdeplot()`, or `df.plot(kind='bar')`
- **Tip**: File paths may have hardcoded Windows paths (e.g., `E:/Binh.code/`) - adjust when moving code
- **Language Note**: Column names and messages often in Vietnamese

### 3. **Image Processing** (`imagine filter.py`, `lọc ảnh.py`)
- **Pattern**: OpenCV (`cv2`) for image I/O and transformation
- **Common Operations**: Resize, convert to grayscale, apply filters
- **Return Pattern**: Display with `cv2.imshow()` + `cv2.waitKey(0)` for blocking interaction
- **Critical**: Always validate image load: `if anh is None: print("Không thể đọc được ảnh")`

### 4. **Specialized Applications**
- **`Duanstartup.py`**: Route optimization using geopy + openrouteservice API
  - Uses Nominatim geocoding (requires `user_agent` param) and distance matrix computation
  - Implements genetic algorithm for TSP (see `init_population()` pattern)
- **`chatbot tự động.py`**: Facebook Graph API integration using requests library
  - Pattern: Extract credentials → construct API URL → POST with parameters
  - **Security**: Contains hardcoded tokens (revoke if exposed)
- **`Filetoiuuhoa.py`**: NumPy + Matplotlib function visualization

## Environment & Dependencies
- **Python 3.x** with `.venv/` virtual environment (present in workspace)
- **Common Libraries**: `pandas`, `numpy`, `matplotlib`, `seaborn`, `opencv-python`, `requests`, `geopy`, `openrouteservice`, `heapq` (stdlib)
- **Data Files**: `train.csv` (Titanic dataset), `vnexpress_news.xlsx`, `*.jpg` images

## Coding Conventions & Language Mix
- **Language**: Primarily English code structure but Vietnamese in:
  - Variable/function names (e.g., `anh` for image, `df` for data)
  - Comments and output messages
  - Column names in datasets
- **Error Handling**: Minimal—mostly print-based (e.g., "Không thể đọc được ảnh")
- **Testing**: No unit tests; validation via print statements and manual script execution
- **File Encoding**: UTF-8 assumed for Vietnamese support

## Development Workflow
1. **Run Scripts**: Execute individual `.py` files directly—no build system
2. **Dependencies**: Install via pip into `.venv/` before running
3. **File Paths**: Some use hardcoded Windows paths—may need adjustment for cross-machine use
4. **Output**: Results printed to console or displayed in windows (CV2, matplotlib)
5. **Data Files**: Assume files exist in workspace root (e.g., `train.csv`, image files)

## Key Implementation Patterns to Preserve
- **Graph return format**: Always `(edges_list, total_weight)` for MST algorithms
- **API pattern**: URL construction + params dict + try-except for requests
- **Data pipeline**: Read → Transform (map/rank/sort) → Visualize
- **Error messages**: Print descriptive Vietnamese messages rather than raise exceptions
- **Image validation**: Check `is None` immediately after `cv2.imread()`

## When Adding New Code
- Follow the single-file independence model—don't create interdependencies
- Use Vietnamese identifiers and output messages for consistency
- Add try-except blocks for I/O operations (file read, API calls)
- Include print validation steps rather than assertions
- Reference full Windows paths for data files if they're external
