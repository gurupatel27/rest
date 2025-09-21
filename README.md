# REST-API-27

A Flask-based REST API that provides access to Indian bank data including bank names, branches, and branch details using IFSC codes.

**Live API**: [https://rest-api-27.vercel.app](https://rest-api-27.vercel.app)

**Total Development Time**: Approximately 5-6 hours
- Database setup and data processing: 2 hour
- API endpoint development: 2 hours  
- Documentation and cleanup: 1-2 hours

## Problem Solving Methodes

### 1. **Data Analysis & Preparation**
- Analyzed the provided `bank.csv` file containing Indian bank branch data
- Identified key fields: IFSC codes, bank names, branch names, addresses, and contact details
- Cleaned and processed the data to ensure consistency and proper formatting

### 2. **Database Design & Implementation**
- Created a SQLite database (`indian_banks.db`) for efficient data storage and retrieval
- Designed a single `branches` table with appropriate columns and indexes
- Implemented database connection utilities in `database.py` for maintainable code

### 3. **API Architecture Design**
- Designed RESTful API endpoints following REST principles:
  - `GET/banks` - Retrieve all unique bank names
  - `GET/branches/<bank_name>` - Get branches by bank name with fuzzy matching
  - `GET/branch/<ifsc_code>` - Get specific branch details by IFSC code

### 4. **Flask Application Development**
- Built the main Flask application in `main.py` with clean, modular code
- Implemented custom JSON response formatting with proper UTF-8 encoding
- Created a home endpoint (`/`) that provides API documentation

### 5. **Testing & Quality Assurance**
- Developed comprehensive unit tests in `test_api.py`
- Tested all endpoints with various scenarios including edge cases
- Verified error handling for invalid inputs and missing data

### 6. **Deployment**
- Provided clear installation and setup instructions
- Deployed the API to Vercel for public access
- Included project structure and development time estimates

## API Endpoints
The API provides three main endpoints for accessing Indian bank data:

### 1. Get All Banks
**Endpoint**: `GET/banks`

**Example Request**:
```bash
curl https://rest-api-27.vercel.app/banks
```

### 2. Get Branches by Bank Name
**Endpoint**: `GET/branches/<bank_name>`

**Example Request**:
```bash
curl https://rest-api-27.vercel.app/branches/STATE%20BANK%20OF%20INDIA
```

### 3. Get Branch Details by IFSC Code
**Endpoint**: `GET/branch/<ifsc_code>`

**Example Request**:
```bash
curl https://rest-api-27.vercel.app/branch/SBIN0000001
```

## How to Use the Project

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

## Project Structure
```
REST-API/
├── main.py              # Main Flask application
├── database.py          # Database connection and utilities
├── test_api.py          # Unit tests for API endpoints
├── requirements.txt     # Python dependencies
├── indian_banks.db      # SQLite database file
├── bank.csv            # Source data file
└── README.md           # Project documentation
```
