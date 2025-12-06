
import tkinter as tk
from tkinter import ttk
from logic_conversions import CONVERSIONS 
from translations import CONVERSIONS_BY_CATEGORY, CATEGORIES, TEXT, VISUAL_LENGUAGES 

class ConverterApp:
    def __init__(self, master):
        self.master = master
        self.current_language = "en" 
        self.master.geometry("400x300")
        
        self._create_widgets()
        self.translate()

    def _create_widgets(self):
        self.language_combo = ttk.Combobox(self.master, values=list(VISUAL_LENGUAGES.values()), state="readonly")
        self.language_combo.set(VISUAL_LENGUAGES["en"])
        self.language_combo.bind("<<ComboboxSelected>>", self.change_language)
        self.language_combo.pack(pady=5)

        self.label_category = tk.Label(self.master, text="Category:") 
        self.label_category.pack()
        self.combo_category = ttk.Combobox(self.master, state="readonly")
        self.combo_category.bind("<<ComboboxSelected>>", self.category_changed) 
        self.combo_category.pack()

        self.label_value = tk.Label(self.master)
        self.label_value.pack()
        self.entry_value = tk.Entry(self.master)
        self.entry_value.pack()

        self.label_type = tk.Label(self.master)
        self.label_type.pack()
        self.combo_type = ttk.Combobox(self.master, state="readonly")
        self.combo_type.pack()

        self.boton_convert = tk.Button(self.master, command=self.convert)
        self.boton_convert.pack(pady=10)
        self.label_result = tk.Label(self.master)
        self.label_result.pack()

    def translate(self):
        t = TEXT[self.current_language] 
        self.master.title(t["title"])
        self.label_category.config(text=t["category"])
        self.label_value.config(text=t["value"])
        self.label_type.config(text=t["type"])
        self.boton_convert.config(text=t["convert"])
        self.label_result.config(text=t["result"])
        
        current_categories = CATEGORIES[self.current_language]
        self.combo_category["values"] = current_categories
        
        if current_categories:
            self.combo_category.set(current_categories[0])
            self.category_changed(None)

    def change_language(self, event):
        selected = self.language_combo.get()
        
        for code, name in VISUAL_LENGUAGES.items():
            if name == selected:
                self.current_language = code
                break
        
        self.translate()

    def category_changed(self, event):
            selected_category_translated = self.combo_category.get()
            
            original_categories = CATEGORIES["es"]
            translated_categories = CATEGORIES[self.current_language]
            
            try:
                index = translated_categories.index(selected_category_translated)
            except ValueError:
                return
                
            original_category = original_categories[index]
            
            if original_category:
                conversion_map = CONVERSIONS_BY_CATEGORY[original_category][self.current_language]
                
                self.combo_type["values"] = list(conversion_map.values())
                
                t = TEXT[self.current_language]
                if conversion_map:
                    first_conversion = list(conversion_map.values())[0]
                    self.combo_type.set(first_conversion)
                else:
                    self.combo_type.set(t["select"])

    def convert(self):
        try:
            self.entry_value.config(bg="white")
            value = float(self.entry_value.get())
            translated_type = self.combo_type.get()
            
            all_conversions = {}
            for category_data in CONVERSIONS_BY_CATEGORY.values():
                all_conversions.update(category_data[self.current_language])
            
            original_type = next((k for k, v in all_conversions.items() if v == translated_type), None)
            
            if original_type is None or original_type not in CONVERSIONS:
                self.label_result.config(text=TEXT[self.current_language]["select"])
                return 
            
            result = CONVERSIONS[original_type](value)
            self.label_result.config(text=f"{TEXT[self.current_language]['result']} {result:.2f}")
            
        except ValueError:
            self.entry_value.config(bg="#ee9f9f")
            self.label_result.config(text=TEXT[self.current_language]["error"])


if __name__ == "__main__":
    root = tk.Tk() 
    app = ConverterApp(root) 
    root.mainloop()

    