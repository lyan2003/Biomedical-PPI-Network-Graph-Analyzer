import tkinter as tk
from tkinter import ttk, messagebox
import requests
import threading


class GeneMapperApp(tk.Tk):
    """
    Desktop application for converting UniProt IDs
    into gene names using the UniProt REST API.
    """

    def __init__(self):
        super().__init__()

        # ----------------------------------------
        # Main Window Configuration
        # ----------------------------------------

        self.title("🧬 UniProt ID to Gene Name Converter")

        self.geometry("650x550")

        self.configure(
            padx=20,
            pady=20
        )

        self.resizable(False, False)

        # ----------------------------------------
        # UI Styling
        # ----------------------------------------

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview.Heading",
            font=("Helvetica", 10, "bold")
        )

        style.configure(
            "TButton",
            font=("Helvetica", 10, "bold"),
            padding=5
        )

        # ----------------------------------------
        # Input Section
        # ----------------------------------------

        lbl_input = ttk.Label(
            self,
            text=(
                "Enter UniProt IDs "
                "(separated by commas or new lines):"
            ),
            font=("Helvetica", 11, "bold")
        )

        lbl_input.pack(
            anchor="w",
            pady=(0, 5)
        )

        # Multi-line text input for UniProt IDs
        self.txt_input = tk.Text(
            self,
            height=5,
            width=70,
            font=("Helvetica", 10)
        )

        self.txt_input.pack(
            pady=(0, 10)
        )

        # ----------------------------------------
        # Action Button
        # ----------------------------------------

        self.btn_convert = ttk.Button(
            self,
            text="🔄 Fetch Gene Names",
            command=self.start_conversion
        )

        self.btn_convert.pack(
            pady=(0, 15)
        )

        # ----------------------------------------
        # Results Table Section
        # ----------------------------------------

        columns = (
            "uniprot_id",
            "gene_name"
        )

        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            height=12
        )

        # Define table headings
        self.tree.heading(
            "uniprot_id",
            text="UniProt ID"
        )

        self.tree.heading(
            "gene_name",
            text="Gene Name"
        )

        # Configure column sizes and alignment
        self.tree.column(
            "uniprot_id",
            width=200,
            anchor="center"
        )

        self.tree.column(
            "gene_name",
            width=350,
            anchor="center"
        )

        # ----------------------------------------
        # Scrollbar Configuration
        # ----------------------------------------

        scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscroll=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # ----------------------------------------
        # Status Bar
        # ----------------------------------------

        self.lbl_status = ttk.Label(
            self,
            text="Status: Ready",
            font=("Helvetica", 9, "italic"),
            foreground="gray"
        )

        self.lbl_status.pack(
            side="bottom",
            anchor="w",
            pady=(10, 0)
        )

    def start_conversion(self):
        """
        Start the UniProt ID conversion process
        using a background thread to keep the UI responsive.
        """

        # Retrieve user input
        raw_input = self.txt_input.get(
            "1.0",
            tk.END
        ).strip()

        # Validate input
        if not raw_input:
            messagebox.showwarning(
                "Input Error",
                "Please enter at least one UniProt ID!"
            )
            return

        # Normalize input separators
        raw_input = raw_input.replace("\n", ",")

        # Create cleaned list of protein IDs
        self.protein_ids = [
            protein.strip()
            for protein in raw_input.split(",")
            if protein.strip()
        ]

        # Clear previous table contents
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Disable button during processing
        self.btn_convert.config(state="disabled")

        # Update status message
        self.lbl_status.config(
            text=(
                f"Status: Fetching data for "
                f"{len(self.protein_ids)} protein(s)..."
            ),
            foreground="blue"
        )

        # Start API requests in a background thread
        threading.Thread(
            target=self.process_ids,
            daemon=True
        ).start()

    def process_ids(self):
        """
        Fetch gene names from the UniProt API
        for each provided protein ID.
        """

        for prot_id in self.protein_ids:

            # UniProt REST API endpoint
            url = (
                f"https://rest.uniprot.org/"
                f"uniprotkb/{prot_id}.json"
            )

            gene_name = ""

            try:
                # Send API request
                response = requests.get(
                    url,
                    timeout=10
                )

                # Successful response
                if response.status_code == 200:

                    data = response.json()

                    try:
                        gene_name = (
                            data["genes"][0]
                            ["geneName"]["value"]
                        )

                    except (KeyError, IndexError):
                        gene_name = "No Gene Name Found"

                # Invalid UniProt ID
                else:
                    gene_name = "Invalid ID / Not Found"

            # Handle connection-related errors
            except requests.exceptions.RequestException:
                gene_name = "Connection Error"

            # Update UI safely from the main thread
            self.after(
                0,
                self.update_table,
                prot_id,
                gene_name
            )

        # Notify completion
        self.after(
            0,
            self.finish_conversion
        )

    def update_table(self, prot_id, gene_name):
        """
        Insert a new result row into the table.
        """

        self.tree.insert(
            "",
            "end",
            values=(prot_id, gene_name)
        )

    def finish_conversion(self):
        """
        Re-enable UI controls and display
        completion message.
        """

        # Re-enable button
        self.btn_convert.config(state="normal")

        # Update status label
        self.lbl_status.config(
            text="Status: Process Completed Successfully!",
            foreground="green"
        )

        # Display completion popup
        messagebox.showinfo(
            "Success",
            "Gene names fetched successfully!"
        )


if __name__ == "__main__":

    # Launch the application
    app = GeneMapperApp()

    app.mainloop()