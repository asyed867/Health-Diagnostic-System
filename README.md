# 🩺 Health Diagnostic Tool (Python)

This is a simple Python program that simulates a **health diagnostic system**.  
It evaluates conditions such as fever, flu, infection, stress, or healthy status based on user inputs.

## 🔹 Features
- Input validation for numeric values and yes/no responses  
- Constants for medical thresholds (fever, HRV, cortisol)  
- Calculates **Heart Rate Variability (HRV)** using a mathematical formula  
- Provides diagnostic results:
  - **Flu** (fever + nausea)  
  - **Infection** (fever without nausea)  
  - **Stress** (low HRV + high cortisol)  
  - **Healthy** (otherwise)  

## 🛠️ Technologies Used
- Python 3  
- Standard library only (`math` module)  

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/health-diagnostic-tool.git