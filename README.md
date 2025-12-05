# Sales ETL Pipeline (Python + Pandas + MySQL)

##  Project Overview
This project is a complete end-to-end ETL (Extract–Transform–Load) pipeline built using Python, Pandas, and MySQL.  
It loads raw sales data from CSV, cleans and transforms it, and loads it into a MySQL database for analytics.

The goal is to simulate real data engineering tasks including:
- Data extraction
- Data cleaning & transformation
- Database loading
- Automation-ready pipeline structure

Python_ETL_Sales/
│
├── data/ # Raw data files sales.csv
├── main.py # Extract, Transform, Load scripts
├── load_transformed.py  # load the cleaned data into mysql using pymsql


##  ETL Pipeline Steps

### **1. Extract**
Reads raw CSV file:
- Loads into Pandas DataFrame  
- Validates file structure  
- Ensures column names match schema  

### **2. Transform**
Data cleaning operations:
- Remove duplicates  
- Handle missing values  
- Create `total_sales` column  
- Convert date format  

### **3. Load**
Inserts cleaned data into MySQL using `PYMYSQL`.

---

## 🛠 Technologies Used
- **Python 3**
- **Pandas**
- **MySQL**
- **PYMYSQL**
- **VS Code**
- **DBeaver**

---

##  Future Enhancements
- Add Airflow scheduling  
- Add Docker container  
- Create Power BI dashboard  
- Add unit tests
