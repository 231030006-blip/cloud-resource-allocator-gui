import tkinter as tk
from tkinter import simpledialog, messagebox

def allocate():
    try:
        cpu = int(e_cpu.get()); ram = int(e_ram.get()); sto = int(e_sto.get())
        users = int(e_users.get())
    except:
        messagebox.showerror("Input error","Enter integer values")
        return
    reqs=[]; out_lines=[]
    for i in range(users):
        c = simpledialog.askinteger("User request", f"User {i+1} CPU:", minvalue=0)
        if c is None: return
        r = simpledialog.askinteger("User request", f"User {i+1} RAM (GB):", minvalue=0)
        if r is None: return
        s = simpledialog.askinteger("User request", f"User {i+1} Storage (GB):", minvalue=0)
        if s is None: return
        reqs.append((c,r,s))
    for (c,r,s) in reqs:
        if c<=cpu and r<=ram and s<=sto:
            out_lines.append(f"Approved  — CPU {c}, RAM {r}GB, STO {s}GB")
            cpu-=c; ram-=r; sto-=s
        else:
            out_lines.append(f"Rejected  — CPU {c}, RAM {r}GB, STO {s}GB")
    out.delete(1.0,"end")
    out.insert("end", "Final Allocation Results\n" + "-"*40 + "\n")
    for i,l in enumerate(out_lines,1):
        out.insert("end", f"User {i}: {l}\n")
    out.insert("end", f"\nRemaining cloud: CPU={cpu}, RAM={ram}GB, STO={sto}GB\n")

root = tk.Tk()
root.title("Simple Cloud Allocator")
root.configure(bg="#0b1221")           # dark navy bg
root.state('zoomed')                   # open maximized on Windows

# centered container
wrap = tk.Frame(root, bg="#0b1221")
wrap.pack(fill="both", expand=True, padx=40, pady=30)

top = tk.Frame(wrap, bg="#0b1221")
top.pack(anchor="n")
tk.Label(top, text="Cloud Capacity", bg="#0b1221", fg="#e6eef8", font=("Segoe UI",14)).pack()

frm = tk.Frame(top, bg="#0b1221")
frm.pack(pady=8)

lbl_cfg = {"bg":"#0b1221","fg":"#cfe8ff","font":("Segoe UI",10)}
ent_cfg = {"width":12,"font":("Segoe UI",10)}

tk.Label(frm,text="CPU cores:", **lbl_cfg).grid(row=0,column=0,sticky="e", padx=6, pady=2)
e_cpu = tk.Entry(frm, **ent_cfg); e_cpu.grid(row=0,column=1,padx=6,pady=2); e_cpu.insert(0,"16")

tk.Label(frm,text="RAM (GB):", **lbl_cfg).grid(row=1,column=0,sticky="e", padx=6, pady=2)
e_ram = tk.Entry(frm, **ent_cfg); e_ram.grid(row=1,column=1,padx=6,pady=2); e_ram.insert(0,"64")

tk.Label(frm,text="Storage (GB):", **lbl_cfg).grid(row=2,column=0,sticky="e", padx=6, pady=2)
e_sto = tk.Entry(frm, **ent_cfg); e_sto.grid(row=2,column=1,padx=6,pady=2); e_sto.insert(0,"500")

tk.Label(frm,text="Number of users:", **lbl_cfg).grid(row=3,column=0,sticky="e", padx=6, pady=6)
e_users = tk.Entry(frm, **ent_cfg); e_users.grid(row=3,column=1,padx=6,pady=6); e_users.insert(0,"3")

# big allocate button (full width of top area)
btn_frame = tk.Frame(top, bg="#0b1221")
btn_frame.pack(fill="x", pady=(4,14), padx=60)
alloc_btn = tk.Button(btn_frame, text="Allocate", command=allocate,
                      bg="#00a3ff", fg="white", font=("Segoe UI",11,"bold"),
                      activebackground="#0085d1", bd=0, padx=10, pady=8)
alloc_btn.pack(fill="x")

# results area (expands)
out_frame = tk.Frame(wrap, bg="#0b1221")
out_frame.pack(fill="both", expand=True, padx=120, pady=(10,40))

out = tk.Text(out_frame, bg="white", fg="#0b2030", font=("Consolas",11))
out.pack(fill="both", expand=True, padx=6, pady=6)

# keyboard: Esc to exit fullscreen (optional)
def on_esc(e): root.destroy()
root.bind("<Escape>", on_esc)

root.mainloop()
