# 🛍️ Omni-Channel E-Commerce Executive BI Dashboard

An interactive Business Intelligence web application built with **Streamlit** and **Plotly** to evaluate omni-channel revenue growth, net profit margins, promotional discount erosion, and return on ad spend (ROAS) across global markets.

## 🔗 Live Application
- **Live Public URL:** `https://nourhan-moustafa-kamel-7kbbvkplz7ejxqxps8fstc.streamlit.app/`

---

## 🖼️ Dashboard Preview
*(Replace placeholders below with your desktop and mobile screenshots before final submission)*

- **Desktop View:** `![Desktop Dashboard](screenshots/desktop_view.png)`
- **Mobile View:** `![Mobile Dashboard](screenshots/mobile_view.png)`

---

## ✨ Key Features
- **Cached Relative Data Pipeline:** Loads `data/ecommerce_omnichannel.csv` via `pathlib` and `@st.cache_data` with zero hardcoded local paths.
- **4 Interactive Sidebar Filters:** Slice data dynamically by Order Date Range, Sales Channel, Market Region, and Product Line with graceful empty-state handling.
- **Executive KPI Metric Cards:** Monitors Gross Revenue, Net Profit, Net Profit Margin, and Blended ROAS against quarterly/annual benchmark targets.
- **4 Interactive Plotly Visuals:**
  1. **Trend:** Monthly Gross Revenue vs. Net Profit trajectory.
  2. **Comparison:** Grouped Sales Channel performance across Product Lines.
  3. **Relationship:** Promotional Discount Rate vs. Net Profit Margin bubble scatter analysis with break-even threshold.
  4. **Drilldown:** Interactive Treemap hierarchy (`Global Portfolio → Market Region → Sales Channel → Product Line`).
- **Automated Insight Callout & CSV Export:** Real-time executive takeaway banner and one-click filtered CSV download.

---

## 💡 3 Actionable Business Recommendations

1. **Restructure Online Marketplace Promotions & Cap Discounts at 20%:**
   - **Finding:** While **Online Marketplace** generates `$22,606` in top-line revenue, it contributes only `$1,352` (`6.0%` margin) in net profit. All `9` loss-making transactions (`-7.3%` average net margin) occur on Marketplace orders discounted at **25%–35%**, where platform commissions (`18%`) and paid ad spend (`15%`) wipe out unit contribution.
   - **Action:** Cap third-party marketplace promotional discounts at **20%** maximum and shift deep-discount clearance inventory to owned channels (**Web Store** and **Mobile App**).
2. **Shift Customer Acquisition Spend Toward Mobile App Retention:**
   - **Finding:** **Mobile App** is the highest-performing channel in both revenue (`$31,891`) and net profit (`$11,004`, `34.5%` net margin) due to lower fulfillment fees (`7%`) and higher ad efficiency (`9%` ad-to-sales ratio).
   - **Action:** Reallocate `20%` of Marketplace paid acquisition budget into Mobile App push-notification loyalty campaigns and VIP early-access drops ahead of the Q4 November–December peak.
3. **Bundle High-Margin Accessories with Footwear Orders:**
   - **Finding:** **Footwear** drives the largest revenue share (`$37,546` across `35%` of total revenue), while **Accessories** delivers the highest unit profit margin (`35.3%`).
   - **Action:** Introduce automated cart cross-sell bundles pairing **Footwear** and **Sportswear** checkouts with discounted **Accessories** add-ons (`5%–10%` bundle offer) to lift blended net profit margin above `28%`.

---

## 🚀 Local Setup & Run

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```
