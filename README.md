# 🛒 Retail Potential

**Retail Potential** is a comprehensive, local-first inventory management and sales analytics dashboard built with Python. It provides a highly interactive web interface (powered by Streamlit) to track supermarket products, alongside a custom Desktop GUI launcher that makes starting the application completely seamless.

---

## ✨ Features

### 📦 Interactive Inventory Management
* **Data Entry Form:** Add products dynamically specifying their Name, Category, Price, Stock Level, and Units Sold.
* **Extensive Categories:** Built-in support for standard supermarket categories including Bakery, Dairy, Fresh Produce, Meat & Seafood, Frozen Foods, and more.
* **Data Persistence:** Uses Streamlit session states to ensure your data remains active as you navigate between different tabs.

### 📊 Dynamic Analytics Dashboard
* **Real-Time KPIs:** Instantly tracks Total Department Revenue and highlights critical low-stock items.
* **Interactive Visualizations (Plotly Express):**
  * **Revenue by Category:** Bar charts showing which departments are generating the most value.
  * **Stock vs. Sales:** Scatter plots mapping inventory levels against units sold, with bubble sizes indicating product price.
* **Smart Filtering:** A sidebar multi-select filter allows you to isolate and analyze specific supermarket categories on the fly.

### ⚠️ Automated Actionable Insights
* **Urgent Restock Alerts:** Automatically filters and flags any items with fewer than 15 units in stock.
* **Exportable Reports:** One-click CSV downloads for low-stock items so store managers can immediately action restock orders.

### 🚀 Desktop GUI Launcher
* **No Terminal Required:** Includes a custom `Tkinter` application (`launcher.py`) that acts as a control panel.
* **Custom Configurations:** Easily change the local server address (e.g., `localhost`) and port (e.g., `8501`) directly from the user interface.
* **One-Click Start:** Starts the server in the background and automatically redirects your default web browser to the dashboard.

---

## 🛠️ Technology Stack
* **Core Logic & Web Framework:** Python & [Streamlit](https://streamlit.io/)
* **Data Manipulation:** [Pandas](https://pandas.pydata.org/) & [NumPy](https://numpy.org/)
* **Data Visualization:** [Plotly Express](https://plotly.com/python/plotly-express/)
* **Desktop Interface:** `tkinter` (Python Standard Library)

---

## ⚙️ Installation & Setup

1. **Clone or Download the Repository**
   Ensure all three primary files (`retail_dashboard.py`, `launcher.py`, and `Launch Dashboard.bat`) are located in the same folder.

2. **Install Required Dependencies**
   Open your terminal or command prompt and run:
   ```bash
   pip install streamlit pandas numpy plotly
   ```

---

## 🚀 How to Run

There are two ways to start the Retail Potential Dashboard:

### Option 1: The Desktop Launcher (Recommended)
1. Double-click the **`Launch Dashboard.bat`** file (or run `python launcher.py`).
2. The *Retail Dashboard Launcher* configuration window will appear.
3. Leave the default settings (Server Address: `localhost`, Port: `8501`).
4. Click **▶ Run Dashboard**. 
5. The server will start in the background and automatically open your web browser to the correct page.
6. When you are finished, you can click **⏹ Stop Server** in the launcher to cleanly shut everything down.

### Option 2: Command Line
If you prefer to bypass the GUI, you can run the Streamlit app directly from your terminal:
```bash
python -m streamlit run retail_dashboard.py
```

---

## 📸 Usage Guide
1. **Initialize:** When you first open the app, the dashboard will be completely empty.
2. **Add Products:** Click on **Inventory Manager** in the left navigation sidebar. Use the form to add a few test products (e.g., "Gala Apples" under "Fresh Produce").
3. **Analyze:** Click back over to the **Dashboard** tab. Watch the charts, revenue metrics, and stock alerts generate instantly based on your newly added inventory!
