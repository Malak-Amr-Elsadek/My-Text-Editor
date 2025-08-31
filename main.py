from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

window = Tk()
window.title("Codingal's Text Editor")
window.geometry("600x500")
window.rowconfigure(0, minsize=800 weight=1)

def open_file():
    """Open a file for editing,"""
    filepath = askopenfilename(
        filepath=[("Text  Files", "*.txt"), ("All Files", "*,*")]
    )
    if not filepath:
        return
    txt_edit.delete(1.0, END)

	with open(filepath, "r") as input_file:
		text = input_file.read()
		txt_edit.insert(END, text)
		input_file.close()
	window.title(f"Codingal's Text Editor - {filepath}")

# Function to Save a file
def save_file():
    # Save the current file as a new file
    filepath = asksaveasfilename(
        defaultextension="txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
    )
    if not filepath:
        return
    with open(filepath, "w") as output_file:
		# Read the edited content and update in the output file