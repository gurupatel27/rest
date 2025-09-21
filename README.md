<<<<<<< HEAD
# rest
=======
# Indian Banks REST API

A Flask-based REST API that provides access to Indian bank data including bank names, branches, and branch details using IFSC codes.

**Live API**: [https://flask-rest--api.vercel.app](https://flask-rest--api.vercel.app)

**Total Development Time**: Approximately 4-6 hours
- Database setup and data processing: 2 hour
- API endpoint development: 2 hours  
- Documentation and cleanup: 1-2 hours

## API Endpoints
The API provides three main endpoints for accessing Indian bank data:

### 1. Get All Banks
**Endpoint**: `GET /banks`

**Description**: Returns a list of all unique bank names in the database.

**Example Request**:
```bash
curl https://flask-rest--api.vercel.app/banks
```

### 2. Get Branches by Bank Name
**Endpoint**: `GET /branches/<bank_name>`

**Description**: Returns all branches for a specific bank. Supports partial matching.

**Example Request**:
```bash
curl https://flask-rest--api.vercel.app/branches/STATE%20BANK%20OF%20INDIA
```

### 3. Get Branch Details by IFSC Code
**Endpoint**: `GET /branch/<ifsc_code>`

**Description**: Returns detailed information for a specific branch using its IFSC code.

**Example Request**:
```bash
curl https://flask-rest--api.vercel.app/branch/SBIN0000001
```

## How to Use the Project

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd project-name
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv api_env
   ```
3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     api_env\Scripts\activate
     ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
5. **Run the application**:
   ```bash
   python main.py
   ```

## Dependencies
All required dependencies are listed in the `requirements.txt` file:

To install all dependencies at once:
```bash
pip install -r requirements.txt
```

## Project Structure
REST-API/
├── main.py              # Main Flask application
├── database.py          # Database connection and utilities
├── test_api.py          # Unit tests for API endpoints
├── requirements.txt     # Python dependencies
├── indian_banks.db      # SQLite database file
├── bank.csv            # Source data file
└── README.md           # Project documentation
>>>>>>> f200f84 (Initial commit)
