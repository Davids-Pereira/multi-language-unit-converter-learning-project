## 🌐 Available Languages

- 🇺🇸 **English** — *You are here*
- 🇪🇸 [Español](README.es.md)
- 🇧🇷 [Português](README.pt.md)

# 🌡️ Multi-Language Unit Converter

A desktop application built with **Python + Tkinter**, designed to convert units of temperature, distance, and mass.  
This project demonstrates **Object-Oriented Programming (OOP)**, **modular architecture**, and **internationalization (i18n)** with dynamic language switching.

---

## 🛠️ Key Skills Demonstrated

- **Object-Oriented Programming:** All logic encapsulated in the `ConverterApp` class.  
- **Modular Architecture:** Conversion functions isolated in `logic_conversions.py`.  
- **Internationalization (i18n):** Interface available in English, Spanish, and Portuguese.  
- **Error Handling:** Input validation with `try/except` and visual feedback.  
- **GUI Development:** Built with Tkinter, featuring dropdown menus, entry fields, and dynamic labels.  

---

## 📂 Project Structure

### 1. **Main Application**  
[`main.py`](main.py)  
Contains the `ConverterApp` class, GUI creation, event handlers, and app state (`self.current_language`).

### 2. **Conversion Logic**  
[`logic_conversions.py`](logic_conversions.py)  
Pure functions for unit conversions. Includes a dynamic dictionary (`CONVERSIONS`) for extensibility.

### 3. **Translations**  
[`translations.py`](translations.py)  
Holds multilingual interface texts and categories for dynamic language switching.

### 4. **Assets**
[`assets/`](assets/)  
Screenshots and visual resources

## 🖼️ Preview

English version:

![English conversion screen](assets/conversion_en.png)
![English conversion screen](assets/conversion.png)

---

## 🧩 Requirements

- Python **3.10+** recommended  
- Tkinter (included by default in Python standard library)  

---

## ▶️ How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/Davids-Pereira/multi-language-unit-converter-learning-project
   cd multi-language-unit-converter-learning-project
   python main.py