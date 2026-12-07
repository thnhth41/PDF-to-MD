import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pypdf

def convertir_pdfs():
    fichiers = filedialog.askopenfilenames(
        title="Sélectionner un ou plusieurs fichiers PDF",
        filetypes=[("Fichiers PDF", "*.pdf")]
    )
    if not fichiers:
        return

    label_statut.config(text="Conversion en cours...", foreground="#2563eb")
    fenetre.update()

    reussis = 0
    erreurs = []

    for pdf_path in fichiers:
        try:
            reader = pypdf.PdfReader(pdf_path)
            pages_md = []
            for index, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                pages_md.append(f"## Page {index}\n\n{text.strip()}")

            output_md_path = os.path.splitext(pdf_path)[0] + ".md"
            with open(output_md_path, "w", encoding="utf-8") as f:
                f.write("\n\n---\n\n".join(pages_md))

            reussis += 1
        except Exception as e:
            erreurs.append(f"{os.path.basename(pdf_path)} : {e}")

    if erreurs:
        label_statut.config(text=f"{reussis} converti(s), {len(erreurs)} erreur(s).", foreground="#dc2626")
        messagebox.showwarning("Conversion terminée avec erreurs", "\n".join(erreurs))
    else:
        label_statut.config(text=f"Succès : {reussis} fichier(s) .md créé(s) !", foreground="#16a34a")
        messagebox.showinfo("Terminé", f"{reussis} fichier(s) converti(s) dans le dossier d'origine.")

# Configuration de la fenêtre
fenetre = tk.Tk()
fenetre.title("Convertisseur PDF → Markdown")
fenetre.geometry("430x200")
fenetre.resizable(False, False)

cadre = ttk.Frame(fenetre, padding=25)
cadre.pack(expand=True, fill="both")

ttk.Label(cadre, text="Convertir des PDF en Markdown", font=("Segoe UI", 13, "bold")).pack(pady=(0, 6))
ttk.Label(cadre, text="Les fichiers .md sont créés au même endroit que les PDF.", font=("Segoe UI", 9)).pack(pady=(0, 18))

ttk.Button(cadre, text="Choisir des fichiers PDF...", command=convertir_pdfs).pack(ipadx=15, ipady=6)

label_statut = ttk.Label(cadre, text="", font=("Segoe UI", 9, "bold"))
label_statut.pack(pady=(15, 0))

fenetre.mainloop()