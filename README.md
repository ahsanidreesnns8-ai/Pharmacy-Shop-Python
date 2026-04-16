# Pharmacy-Shop-Python
This Project is for Pharmacy Shop that will facilitate the customer.
# Pharmacy Management System 💊

A terminal-based Python application developed as a **1st Semester project** to simulate a pharmacy point-of-sale (POS) system. This program manages customer data, handles item selection from a medical catalog, calculates discounts, and processes payments.

## ✨ Key Features

- **Robust Input Validation:**
  - Ensures customer names contain only alphabetic characters.
  - Validates that phone numbers are numeric and exactly 11 digits long.
  - Prevents empty address fields.
- **Medical Catalog:** Displays a list of common medicines (e.g., Panadol, Disprin, Dicloran) with real-time pricing.
- **Advanced Cart Management:**
  - Dynamic addition of items with quantity checks.
  - Option to review and remove specific items from the cart before finalizing.
  - Real-time total and item count updates.
- **Smart Billing & Payments:**
  - Automatically applies a 10% discount on the total bill.
  - Supports **Cash** payments (with change calculation) and **Online** payment simulation.
- **Professional Receipts:** Generates a detailed final receipt including timestamps and customer information.

## 🛠️ Technical Implementation

- **Data Structures:** Utilizes `dictionaries` for the product catalog and customer summaries, and `lists` for cart management.
- **Logic Flow:** Implements nested `while` loops for continuous shopping and `if-else` blocks for conditional processing.
- **Formatting:** Uses f-strings for aligned, table-like console output.

## 🚀 Getting Started

1. **Clone the file:** Download `Pharmacy(1st Semester) Project.py`.
2. **Run the script:**
   ```bash
   python "Pharmacy(1st Semester) Project.py"

## Author
M. Ahsan Idrees
