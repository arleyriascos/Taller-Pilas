"""
PORT CONTAINER YARD - STACK MANAGEMENT SYSTEM (GUI VERSION)
-------------------------------------------------------------
Real-world problem:
In a port container yard, containers are physically stacked one on top
of another because horizontal space is limited. A crane can ONLY access
the container on top of a stack (tower). This is a perfect real-life
example of a STACK data structure (LIFO: Last In, First Out).

Data Structure used: STACK
- push  -> a new container is placed on top of the tower
- pop   -> the top container is removed from the tower
- peek  -> check the top container without removing it
- is_empty -> check if the tower has no containers

Note on implementation:
We use a Python list as the internal storage for the stack, but the
ContainerStack class only exposes stack operations (push, pop, peek,
is_empty, size, clear, get_items). Conceptually, the object we are
working with IS a Stack, not a general-purpose list.

This version uses tkinter (Python's standard GUI library, no external
installation required) so the user can interact with the stack through
buttons and text fields instead of a text-based menu.
"""

import tkinter as tk
from tkinter import ttk, messagebox


class Container:
    """Represents a single real-world shipping container."""

    def __init__(self, code, weight, destination):
        self.code = code
        self.weight = weight
        self.destination = destination

    def __str__(self):
        return f"{self.code} | {self.weight} tons | {self.destination}"


class ContainerStack:
    """Manages a tower of containers using STACK (LIFO) logic."""

    def __init__(self):
        # Internal storage. Only stack operations are allowed on this list.
        self.items = []

    def push(self, container):
        """Add a new container on top of the stack. O(1)"""
        self.items.append(container)

    def pop(self):
        """Remove and return the top container. O(1)"""
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        """Return the top container without removing it. O(1)"""
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        """Return True if the stack has no containers. O(1)"""
        return len(self.items) == 0

    def size(self):
        """Return the number of containers currently stacked. O(1)"""
        return len(self.items)

    def clear(self):
        """Remove all containers from the stack."""
        self.items = []

    def get_items_top_to_bottom(self):
        """Return the containers ordered from top to bottom (for display)."""
        return list(reversed(self.items))


class ContainerYardApp:
    """Graphical User Interface for the Container Yard Stack system."""

    def __init__(self, root):
        self.stack = ContainerStack()

        self.root = root
        self.root.title("Port Container Yard - Stack Management System")
        self.root.geometry("520x520")
        self.root.resizable(False, False)

        self._build_input_section()
        self._build_button_section()
        self._build_stack_view_section()
        self._build_status_section()

        self._refresh_view()

    # ---------- UI construction ----------

    def _build_input_section(self):
        frame = ttk.LabelFrame(self.root, text="New Container Data")
        frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame, text="Code:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.code_entry = ttk.Entry(frame, width=25)
        self.code_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Weight (tons):").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.weight_entry = ttk.Entry(frame, width=25)
        self.weight_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Destination:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.destination_entry = ttk.Entry(frame, width=25)
        self.destination_entry.grid(row=2, column=1, padx=5, pady=5)

    def _build_button_section(self):
        frame = ttk.Frame(self.root)
        frame.pack(fill="x", padx=10, pady=5)

        ttk.Button(frame, text="Add Container (push)", command=self.on_push).grid(
            row=0, column=0, padx=4, pady=4, sticky="ew")
        ttk.Button(frame, text="Remove Top (pop)", command=self.on_pop).grid(
            row=0, column=1, padx=4, pady=4, sticky="ew")
        ttk.Button(frame, text="Check Top (peek)", command=self.on_peek).grid(
            row=1, column=0, padx=4, pady=4, sticky="ew")
        ttk.Button(frame, text="Clear Stack", command=self.on_clear).grid(
            row=1, column=1, padx=4, pady=4, sticky="ew")

        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)

    def _build_stack_view_section(self):
        frame = ttk.LabelFrame(self.root, text="Container Yard Stack (top to bottom)")
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.stack_listbox = tk.Listbox(frame, font=("Consolas", 11))
        self.stack_listbox.pack(fill="both", expand=True, padx=8, pady=8)

        self.size_label = ttk.Label(frame, text="Total containers: 0")
        self.size_label.pack(pady=(0, 8))

    def _build_status_section(self):
        self.status_label = ttk.Label(
            self.root, text="Ready.", foreground="blue", anchor="w"
        )
        self.status_label.pack(fill="x", padx=10, pady=(0, 10))

    # ---------- Button actions ----------

    def on_push(self):
        code = self.code_entry.get().strip()
        weight_text = self.weight_entry.get().strip()
        destination = self.destination_entry.get().strip()

        if code == "" or destination == "":
            self._set_status("Invalid data. Code and destination are required.", error=True)
            return

        try:
            weight = float(weight_text)
        except ValueError:
            self._set_status("Invalid weight. Please enter a number.", error=True)
            return

        self.stack.push(Container(code, weight, destination))
        self._set_status(f"Container {code} placed on top of the stack.")
        self._clear_inputs()
        self._refresh_view()

    def on_pop(self):
        removed = self.stack.pop()
        if removed is None:
            self._set_status("The stack is empty. No containers to remove.", error=True)
            messagebox.showinfo("Empty Stack", "There are no containers to remove.")
        else:
            self._set_status(f"Container removed from top: {removed}")
        self._refresh_view()

    def on_peek(self):
        top = self.stack.peek()
        if top is None:
            self._set_status("The stack is empty. Nothing to check.", error=True)
            messagebox.showinfo("Empty Stack", "There are no containers to check.")
        else:
            messagebox.showinfo("Top Container", f"Top container:\n{top}")
            self._set_status(f"Checked top container: {top}")

    def on_clear(self):
        if self.stack.is_empty():
            self._set_status("The stack is already empty.", error=True)
            return
        confirm = messagebox.askyesno("Confirm", "Remove ALL containers from the stack?")
        if confirm:
            self.stack.clear()
            self._set_status("Stack cleared. All containers removed.")
            self._refresh_view()

    # ---------- Helpers ----------

    def _clear_inputs(self):
        self.code_entry.delete(0, tk.END)
        self.weight_entry.delete(0, tk.END)
        self.destination_entry.delete(0, tk.END)

    def _set_status(self, message, error=False):
        self.status_label.config(text=message, foreground="red" if error else "blue")

    def _refresh_view(self):
        self.stack_listbox.delete(0, tk.END)
        items_top_to_bottom = self.stack.get_items_top_to_bottom()

        if not items_top_to_bottom:
            self.stack_listbox.insert(tk.END, "  The stack is empty.")
        else:
            for index, container in enumerate(items_top_to_bottom):
                if index == 0:
                    label = f"[TOP]  {container}"
                elif index == len(items_top_to_bottom) - 1:
                    label = f"[BASE] {container}"
                else:
                    label = f"       {container}"
                self.stack_listbox.insert(tk.END, label)

        self.size_label.config(text=f"Total containers: {self.stack.size()}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ContainerYardApp(root)
    root.mainloop()
