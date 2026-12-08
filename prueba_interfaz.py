"""Demostración reproducible: pulsa los botones reales y verifica la interfaz."""
import tempfile
from pathlib import Path
import tkinter as tk
from tkinter import ttk
from main import InterfazBanco
from banco import Banco, BaseDatos
import subprocess
import sys

with tempfile.TemporaryDirectory() as tmp:
    ruta=Path(tmp)/'demo.sqlite3'
    def iniciar():
        root=tk.Tk(); root.geometry('900x550+20+20')
        app=InterfazBanco(root,Banco(BaseDatos(ruta))); root.update()
        return root,app
    def pulsar(widget,texto):
        for hijo in widget.winfo_children():
            if isinstance(hijo,ttk.Button) and hijo.cget('text')==texto:
                hijo.invoke(); return True
            if pulsar(hijo,texto): return True
        return False
    def evidencia(nombre,saldo,filas):
        root.update(); assert app.saldo.get()==saldo; assert len(app.tabla.get_children())==filas
        print(nombre, saldo, filas, app.estado.get())
        if '--capturas' in sys.argv:
            from PIL import ImageGrab
            ImageGrab.grab().save(Path(__file__).parent/'evidencias'/f'{nombre}.png')
    root,app=iniciar()
    app.nombre.set('Ana López'); assert pulsar(root,'Crear cuenta'); evidencia('01_apertura','$0.00',0)
    app.importe.set('1000.00'); assert pulsar(root,'Depositar'); evidencia('02_deposito','$1,000.00',1)
    app.importe.set('350.00'); assert pulsar(root,'Retirar'); evidencia('03_retiro','$650.00',2)
    app.importe.set('700'); assert pulsar(root,'Retirar'); evidencia('04_rechazo','$650.00',2)
    app.importe.set('10.999'); assert pulsar(root,'Depositar'); evidencia('05_invalido','$650.00',2)
    root.destroy(); root,app=iniciar(); app.numero.set('0001'); assert pulsar(root,'Buscar'); evidencia('06_reinicio','$650.00',2)
    app.importe.set('650'); assert pulsar(root,'Retirar'); evidencia('07_saldo_cero','$0.00',3)
    root.destroy()
