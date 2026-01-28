<h1>📊 Customer Churn Analysis</h1>
<h3>Python | PostgreSQL | Power BI</h3>

<hr>

<h2>🔍 Project Overview</h2>
<p>
This project performs an <b>end-to-end Customer Churn Analysis</b> using real-world analytics tools.
It covers the complete data lifecycle:
</p>

<ul>
  <li>Data loading & analysis (Python)</li>
  <li>Churn prediction (Machine Learning)</li>
  <li>SQL-based analytics (PostgreSQL)</li>
  <li>Interactive business dashboard (Power BI)</li>
</ul>

<p>
The goal is to identify customer churn patterns and present actionable insights
in a professional, decision-ready dashboard.
</p>

<hr>

<h2>🛠 Tech Stack</h2>
<ul>
  <li>Python 3.10+</li>
  <li>Pandas, Scikit-learn</li>
  <li>psycopg2 / SQLAlchemy</li>
  <li>PostgreSQL 16</li>
  <li>Power BI Desktop</li>
  <li>VS Code</li>
  <li>Git & GitHub</li>
</ul>

<hr>

<h2>📁 Project Structure</h2>

<pre>
CUSTOMER_CHURN_ANALYSIS
├── data
│   ├── customer_churn.csv.csv
│   └── customer_churn_for_powerbi.csv
│
├── python
│   ├── 01_data_loading.py
│   ├── 02_logistic_regression.py
│   ├── 03_export_data.py
│   └── 04_postgres_connection.py
│
├── sql
│   ├── 01_table_creation.sql
│   └── 02_data_analysis.sql
│
├── powerbi
│   ├── screenshots
│   │   ├── dashboard_overview.png
│   │   ├── kpi_cards.png
│   │   └── filters_demo.png
│   └── Customer_Churn_Analysis_Dashboard.pbix
│
└── README.md
</pre>

<hr>

<h2>📊 Power BI Dashboard</h2>

<h3>Dashboard Overview</h3>
<p align="center">
  <img src="powerbi/screenshots/dashboard_overview.png"
       alt="Customer Churn Dashboard Overview"
       width="900">
</p>

<h3>KPI Cards</h3>
<p align="center">
  <img src="powerbi/screenshots/kpi_cards.png"
       alt="Customer Churn KPI Cards"
       width="700">
</p>

<h3>Filters & Interactivity</h3>
<p align="center">
  <img src="powerbi/screenshots/filters_demo.png"
       alt="Customer Churn Filters Demo"
       width="700">
</p>

<h4>Dashboard Features</h4>
<ul>
  <li>Total Customers</li>
  <li>Churned Customers</li>
  <li>Churn Rate</li>
  <li>Churn by Gender</li>
  <li>Churn by Monthly Bill</li>
  <li>Interactive Filters (Gender & Location)</li>
</ul>

<hr>

<h2>🧠 Machine Learning (Python)</h2>

<p><b>Model Used:</b> Logistic Regression</p>

<p><b>Features:</b></p>
<ul>
  <li>Age</li>
  <li>Subscription Length</li>
  <li>Monthly Bill</li>
  <li>Total Usage (GB)</li>
</ul>

<p><b>Target:</b> Churn (0 = Not Churned, 1 = Churned)</p>

<p><b>Results:</b></p>
<ul>
  <li>Accuracy ~50% (baseline model)</li>
  <li>Confusion matrix & classification report included</li>
</ul>

<p><b>File:</b> <code>python/02_logistic_regression.py</code></p>

<hr>

<h2>🗄 PostgreSQL (SQL Analysis)</h2>

<p><b>Database:</b> customer_churn_db</p>
<p><b>Table:</b> customer_churn</p>

<p><b>Key SQL Insights:</b></p>
<ul>
  <li>Total customers</li>
  <li>Churn distribution</li>
  <li>Churn rate</li>
  <li>Churn by gender</li>
  <li>Churn by subscription length</li>
</ul>

<p><b>SQL Files:</b></p>
<ul>
  <li><code>sql/01_table_creation.sql</code></li>
  <li><code>sql/02_data_analysis.sql</code></li>
</ul>

<hr>

<h2>⚙️ Setup Instructions (Run on Any Laptop)</h2>

<h3>1️⃣ Install Python Dependencies</h3>
<pre>
pip install pandas scikit-learn psycopg2-binary sqlalchemy
</pre>

<p>Install:</p>
<ul>
  <li>PostgreSQL 16</li>
  <li>Power BI Desktop</li>
</ul>

<h3>2️⃣ Run Python Analysis</h3>
<pre>
python python/01_data_loading.py
python python/02_logistic_regression.py
</pre>

<h3>3️⃣ Export Data for Power BI</h3>
<pre>
python python/03_export_data.py
</pre>

<h3>4️⃣ PostgreSQL Setup</h3>
<ul>
  <li>Create database: <b>customer_churn_db</b></li>
  <li>Run: <code>sql/01_table_creation.sql</code></li>
  <li>Import CSV into PostgreSQL</li>
  <li>Run: <code>sql/02_data_analysis.sql</code></li>
</ul>

<h3>5️⃣ PostgreSQL Connection via Python</h3>
<pre>
python python/04_postgres_connection.py
</pre>

<h3>6️⃣ Power BI</h3>
<ul>
  <li>Open <code>powerbi/Customer_Churn_Analysis_Dashboard.pbix</code></li>
  <li>Update CSV data source path if required</li>
  <li>Refresh visuals</li>
</ul>

<hr>

<h2>🎯 Business Insights</h2>
<ul>
  <li>Churn rate is evenly distributed (~50%)</li>
  <li>Gender is not a major churn driver</li>
  <li>Monthly billing shows churn consistency</li>
  <li>Subscription length has minor churn variation</li>
</ul>

<hr>

<h2>👤 Author</h2>
<p>
<b>KIRAN HB</b><br>
Data Analyst | Python | SQL | Power BI
</p>
