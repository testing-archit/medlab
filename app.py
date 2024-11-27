import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
import os

# Import reportlab for PDF generation
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

class MedLabBookingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MedLab Test Booking")
        self.root.geometry("800x800")

        # Predefined data from original script
        self.doctors = [
            "Dr. Vipul Verma",
            "Dr. Manoj Sondhi", 
            "Dr. Krishna Kumar Tripathi", 
            "Dr. Rachnindar Kaur"
        ]

        self.doctor_phones = [
            "+91 8124482169",
            "+91 8128891967",
            "+91 8127083152",
            "+91 8123046122"
        ]

        self.doctor_addresses = [
            "3-F, Jaypee nagar",
            "11-7, M.G.Road", 
            "G-2, Kailash Nagar", 
            "9-C, Khandari road"
        ]

        self.age_groups = [
            "0 to 1 years",
            "2 to 10 years", 
            "11 to 18 years", 
            "Above 18"
        ]

        # Create GUI elements
        self.create_widgets()

    def create_widgets(self):
        # Name Input
        tk.Label(self.root, text="Name:", font=('Arial', 12)).pack(pady=5)
        self.name_var = tk.StringVar()
        name_entry = tk.Entry(self.root, textvariable=self.name_var, font=('Arial', 12), width=30)
        name_entry.pack(pady=5)

        # Age Input
        tk.Label(self.root, text="Age:", font=('Arial', 12)).pack(pady=5)
        self.age_var = tk.IntVar()
        age_entry = tk.Entry(self.root, textvariable=self.age_var, font=('Arial', 12), width=30)
        age_entry.pack(pady=5)

        # Age Group Selection
        tk.Label(self.root, text="Select Age Group:", font=('Arial', 12)).pack(pady=5)
        self.age_group_var = tk.StringVar()
        age_dropdown = ttk.Combobox(self.root, textvariable=self.age_group_var, 
                                     values=self.age_groups, width=27)
        age_dropdown.pack(pady=5)
        age_dropdown.set("Select Age Group")

        # Gender Selection
        tk.Label(self.root, text="Select Gender:", font=('Arial', 12)).pack(pady=5)
        self.gender_var = tk.StringVar()
        gender_dropdown = ttk.Combobox(self.root, textvariable=self.gender_var, 
                                        values=["male", "female", "other"], width=27)
        gender_dropdown.pack(pady=5)
        gender_dropdown.set("Select Gender")

        # Submit Button
        submit_button = tk.Button(self.root, text="Find Tests", command=self.show_tests, 
                                  font=('Arial', 12))
        submit_button.pack(pady=10)

        # Results Frame
        self.results_frame = tk.Frame(self.root)
        self.results_frame.pack(pady=10)

        # Test Selection Frame
        self.test_selection_frame = tk.Frame(self.root)
        self.test_selection_frame.pack(pady=10)

    def show_tests(self):
        # Clear previous results
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        for widget in self.test_selection_frame.winfo_children():
            widget.destroy()

        # Validate inputs
        if not self.name_var.get():
            messagebox.showerror("Error", "Please enter your name")
            return

        try:
            age = self.age_var.get()
        except tk.TclError:
            messagebox.showerror("Error", "Please enter a valid age")
            return

        if not self.age_group_var.get() or self.age_group_var.get() == "Select Age Group":
            messagebox.showerror("Error", "Please select an age group")
            return

        if not self.gender_var.get() or self.gender_var.get() == "Select Gender":
            messagebox.showerror("Error", "Please select a gender")
            return

        # Determine test details based on age group and gender
        tests = []
        costs = []
        
        # 0 to 1 years
        if self.age_group_var.get() == "0 to 1 years":
            tests = [
                "1. Blood group with Rh factor",
                "2. Immunoglobulin assessment",
                "3. Polymerase chain reaction and HIV screening",
                "4. Liver Function Tests to assess neonatal jaundice"
            ]
            costs = [145, 1000, 2000, 500]

        # 2 to 10 years
        elif self.age_group_var.get() == "2 to 10 years":
            if self.gender_var.get() == "male":
                tests = [
                    "1. Complete Blood Count (CBC)",
                    "2. Blood Chemistry Tests",
                    "3. Testosterone Levels",
                    "4. Tuberculosis (TB) Test",
                    "5. Lead Exposure Blood Testing"
                ]
                costs = [250, 550, 750, 550, 1150]
            elif self.gender_var.get() == "female":
                tests = [
                    "1. Complete Blood Count (CBC)",
                    "2. Blood Chemistry Tests",
                    "3. Follicle-Stimulating Hormone Levels",
                    "4. Tuberculosis (TB) Test",
                    "5. Lead Exposure Blood Testing"
                ]
                costs = [1450, 800, 750, 1000, 1400]
            else:  # other
                tests = [
                    "1. Complete Blood Count (CBC)",
                    "2. Electrolyte panel",
                    "3. Liver function tests",
                    "4. Hormone level checks",
                    "5. Bone density scan"
                ]
                costs = [2500, 650, 550, 1450, 750]

        # 11 to 18 years
        elif self.age_group_var.get() == "11 to 18 years":
            if self.gender_var.get() == "female":
                tests = [
                    "1. Complete Blood Count (CBC)",
                    "2. Blood Chemistry Tests",
                    "3. Screening for HIV and STDs",
                    "4. Radiography - Chest x-ray",
                    "5. Abdominal ultrasound",
                    "6. Gynecological Examination"
                ]
                costs = [200, 300, 800, 300, 1000, 500]
            elif self.gender_var.get() == "male":
                tests = [
                    "1. Complete Blood Count (CBC)",
                    "2. Blood Chemistry Tests",
                    "3. Screening for HIV and STDs",
                    "4. Radiography - Chest x-ray",
                    "5. Abdominal ultrasound"
                ]
                costs = [200, 300, 800, 300, 1000]
            else:  # other
                tests = [
                    "1. Blood Chemistry Tests",
                    "2. Complete Blood Count (CBC)",
                    "3. Electrolyte panel",
                    "4. Liver function tests",
                    "5. Hormone level checks",
                    "6. Bone density scan",
                    "7. Thyroid function tests"
                ]
                costs = [300, 200, 400, 500, 600, 1500, 500]

        # Above 18 years
        elif self.age_group_var.get() == "Above 18":
            # Use the specific age ranges and genders from original script
            if 18 <= age < 30:
                if self.gender_var.get() == "female":
                    tests = [
                        "1. Blood Pressure and Body Mass Index",
                        "2. Complete Blood Count",
                        "3. Liver function tests",
                        "4. Renal function tests",
                        "5. Lipid profile analysis",
                        "6. Blood sugar levels",
                        "7. HIV and Hepatitis Screening",
                        "8. Breast Examination"
                    ]
                    costs = [650, 475, 700, 750, 850, 400, 850, 1000]
                elif self.gender_var.get() == "male":
                    tests = [
                        "1. Blood Pressure and Body Mass Index",
                        "2. Complete Blood Count",
                        "3. Liver function tests",
                        "4. Renal function tests",
                        "5. Lipid profile analysis",
                        "6. Blood sugar levels",
                        "7. HIV and Hepatitis Screening"
                    ]
                    costs = [650, 475, 700, 750, 850, 400, 850]
                else:  # other
                    tests = [
                        "1. Complete Blood Count",
                        "2. Electrolyte panel",
                        "3. Liver function tests",
                        "4. Hormone level checks",
                        "5. Lipid profile",
                        "6. Blood glucose testing"
                    ]
                    costs = [475, 750, 700, 1000, 850, 400]
            else:
                # For simplicity, I'll use a similar pattern for other age ranges
                tests = [
                    "1. Comprehensive Blood Panel",
                    "2. Hormone Level Check",
                    "3. Cardiovascular Health Screening",
                    "4. Bone Density Scan"
                ]
                costs = [650, 1000, 2300, 1000]

        # Randomly select a doctor
        doctor_index = random.randint(0, len(self.doctors) - 1)
        selected_doctor = self.doctors[doctor_index]
        selected_doctor_phone = self.doctor_phones[doctor_index]
        selected_doctor_address = self.doctor_addresses[doctor_index]

        # Store doctor and patient details for PDF generation
        self.patient_name = self.name_var.get()
        self.patient_age = self.age_var.get()
        self.patient_gender = self.gender_var.get()
        self.patient_age_group = self.age_group_var.get()
        
        self.selected_doctor = selected_doctor
        self.selected_doctor_phone = selected_doctor_phone
        self.selected_doctor_address = selected_doctor_address

        # Display doctor details
        tk.Label(self.results_frame, text="Selected Doctor:", font=('Arial', 12, 'bold')).pack()
        tk.Label(self.results_frame, text=selected_doctor, font=('Arial', 10)).pack()
        tk.Label(self.results_frame, text=f"Phone: {selected_doctor_phone}", font=('Arial', 10)).pack()
        tk.Label(self.results_frame, text=f"Address: {selected_doctor_address}", font=('Arial', 10)).pack()

        # Display tests with checkboxes for selection
        tk.Label(self.test_selection_frame, text="\nRecommended Tests:", font=('Arial', 12, 'bold')).pack()
        
        # Variables to track selected tests
        self.test_vars = []
        for i, (test, cost) in enumerate(zip(tests, costs), 1):
            var = tk.BooleanVar(value=True)  # Default all tests selected
            self.test_vars.append((var, test, cost))
            cb = tk.Checkbutton(self.test_selection_frame, 
                                text=f"{test} (₹{cost})", 
                                variable=var, 
                                font=('Arial', 10))
            cb.pack(anchor='w')

        # Total Cost Button
        total_button = tk.Button(self.test_selection_frame, text="Calculate Total", 
                                 command=self.calculate_total, 
                                 font=('Arial', 12))
        total_button.pack(pady=10)

        # PDF Generation Button
        pdf_button = tk.Button(self.test_selection_frame, text="Generate PDF Report", 
                                command=self.generate_pdf, 
                                font=('Arial', 12))
        pdf_button.pack(pady=10)

    def calculate_total(self):
        # Calculate total similar to original script
        self.total_cost = sum(cost for var, test, cost in self.test_vars if var.get())
        self.gst = self.total_cost * 0.18  # 18% GST
        self.total_with_gst = self.total_cost + self.gst

        # Store selected tests for PDF generation
        self.selected_tests = [
            (test, cost) for var, test, cost in self.test_vars if var.get()
        ]

        # Show total cost in a message box
        messagebox.showinfo("Total Cost", 
                            f"Total Test Cost: ₹{self.total_cost}\n"
                            f"GST (18%): ₹{self.gst:.2f}\n"
                            f"Total Amount: ₹{self.total_with_gst:.2f}")

    def generate_pdf(self):
        # Check if tests have been calculated
        if not hasattr(self, 'total_with_gst'):
            messagebox.showerror("Error", "Please first calculate the total cost of tests")
            return

        # Open file dialog to choose save location
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")]
        )

        if not file_path:
            return  # User cancelled save

        # Create PDF
        doc = SimpleDocTemplate(file_path, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []

        # Title
        title = Paragraph("MedLab Test Booking Report", styles['Title'])
        story.append(title)
        story.append(Spacer(1, 12))

        # Patient Details
        patient_details = [
            ["Patient Details"],
            ["Name", self.patient_name],
            ["Age", str(self.patient_age)],
            ["Gender", self.patient_gender],
            ["Age Group", self.patient_age_group]
        ]
        patient_table = Table(patient_details, colWidths=[200, 300])
        patient_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.grey),
            ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,0), 12),
            ('BOTTOMPADDING', (0,0), (-1,0), 12),
            ('BACKGROUND', (0,1), (-1,-1), colors.beige),
            ('GRID', (0,0), (-1,-1), 1, colors.black)
        ]))
        story.append(patient_table)
        story.append(Spacer(1, 12))

        # Doctor Details
        doctor_details = [
            ["Doctor Details"],
            ["Name", self.selected_doctor],
            ["Phone", self.selected_doctor_phone],
            ["Address", self.selected_doctor_address]
        ]
        doctor_table = Table(doctor_details, colWidths=[200, 300])
        doctor_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.grey),
            ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,0), 12),
            ('BOTTOMPADDING', (0,0), (-1,0), 12),
            ('BACKGROUND', (0,1), (-1,-1), colors.beige),
            ('GRID', (0,0), (-1,-1), 1, colors.black)
        ]))
        story.append(doctor_table)
        story.append(Spacer(1, 12))

        # Selected Tests
        tests_details = [["Test", "Cost (₹)"]]
        tests_details.extend([(test, f"₹{cost}") for test, cost in self.selected_tests])
        tests_details.append(["Subtotal", f"₹{self.total_cost}"])
        tests_details.append(["GST (18%)", f"₹{self.gst:.2f}"])
        tests_details.append(["Total Amount", f"₹{self.total_with_gst:.2f}"])

        tests_table = Table(tests_details, colWidths=[400, 150])
        tests_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.grey),
            ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,0), 12),
            ('BOTTOMPADDING', (0,0), (-1,0), 12),
            ('BACKGROUND', (0,1), (-1,-1), colors.beige),
            ('GRID', (0,0), (-1,-1), 1, colors.black)
        ]))
        story.append(tests_table)

        # Build PDF
        doc.build(story)

        # Notify user
        messagebox.showinfo("PDF Generated", f"Report saved to {file_path}")

def main():
    root = tk.Tk()
    app = MedLabBookingApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()