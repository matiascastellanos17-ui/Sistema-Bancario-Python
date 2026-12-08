"""Interfaz gráfica del sistema bancario educativo."""
import tkinter as tk
from tkinter import ttk
import sqlite3
from banco import Banco, BaseDatos


def moneda(centavos):
    return f'${centavos // 100:,}.{centavos % 100:02d}'


class InterfazBanco:
    def __init__(self, ventana, banco):
        self.ventana, self.banco = ventana, banco
        self.cuenta = None
        ventana.title('Sistema bancario')
        ventana.geometry('900x550')
        ventana.minsize(800, 480)
        ventana.configure(bg='#f0f4f8')
        estilo = ttk.Style(ventana)
        estilo.theme_use('clam')
        estilo.configure('TFrame', background='#f0f4f8')
        estilo.configure('TLabelframe', background='#f0f4f8', padding=12)
        estilo.configure('TLabelframe.Label', background='#f0f4f8', font=('Arial',12,'bold'))
        estilo.configure('TLabel', background='#f0f4f8', foreground='#183047', font=('Arial',11))
        estilo.configure('Accent.TButton', background='#245995', foreground='white', padding=6)
        estilo.map('Accent.TButton', background=[('active','#174475')])
        marco = ttk.Frame(ventana, padding=18)
        marco.pack(fill='both', expand=True)
        ttk.Label(marco,text='Operaciones bancarias',font=('Arial',22,'bold')).pack(anchor='w',pady=(0,12))
        superior = ttk.Frame(marco); superior.pack(fill='x')
        superior.columnconfigure((0,1),weight=1)
        abrir = ttk.LabelFrame(superior,text='Abrir cuenta'); abrir.grid(row=0,column=0,sticky='nsew',padx=(0,6))
        buscar = ttk.LabelFrame(superior,text='Consultar cuenta'); buscar.grid(row=0,column=1,sticky='nsew',padx=(6,0))
        self.nombre = tk.StringVar(); self.numero = tk.StringVar(); self.importe = tk.StringVar()
        self.titular = tk.StringVar(value='Titular: —'); self.saldo = tk.StringVar(value='$0.00')
        self.estado = tk.StringVar(value='Abre una cuenta o busca una existente.')
        ttk.Label(abrir,text='Nombre del titular').pack(anchor='w')
        ttk.Entry(abrir,textvariable=self.nombre).pack(fill='x',pady=4)
        ttk.Button(abrir,text='Crear cuenta',command=self.crear,style='Accent.TButton').pack(anchor='w')
        ttk.Label(buscar,text='Número de cuenta').pack(anchor='w')
        linea=ttk.Frame(buscar); linea.pack(fill='x',pady=4)
        ttk.Entry(linea,textvariable=self.numero).pack(side='left',fill='x',expand=True)
        ttk.Button(linea,text='Buscar',command=self.buscar).pack(side='left',padx=(6,0))
        ttk.Label(buscar,textvariable=self.titular,font=('Arial',11,'bold')).pack(anchor='w')
        op=ttk.LabelFrame(marco,text='Operaciones'); op.pack(fill='x',pady=12)
        saldo=ttk.Frame(op); saldo.pack(side='left',padx=(0,35))
        ttk.Label(saldo,text='Saldo disponible').pack(anchor='w')
        ttk.Label(saldo,textvariable=self.saldo,font=('Arial',20,'bold')).pack(anchor='w')
        importe=ttk.Frame(op); importe.pack(side='left',padx=10)
        ttk.Label(importe,text='Importe (MXN)').pack(anchor='w')
        ttk.Entry(importe,textvariable=self.importe,width=18).pack()
        ttk.Button(op,text='Depositar',command=lambda:self.operar('Depósito'),style='Accent.TButton').pack(side='left',padx=5)
        ttk.Button(op,text='Retirar',command=lambda:self.operar('Retiro')).pack(side='left',padx=5)
        self.mensaje=ttk.Label(marco,textvariable=self.estado,wraplength=820); self.mensaje.pack(side='bottom',anchor='w',pady=(10,0))
        hist=ttk.LabelFrame(marco,text='Historial de movimientos'); hist.pack(fill='both',expand=True)
        self.tabla=ttk.Treeview(hist,columns=('fecha','tipo','importe','saldo'),show='headings',height=4)
        for col,titulo,ancho in [('fecha','Fecha y hora',250),('tipo','Operación',120),('importe','Importe (MXN)',140),('saldo','Saldo (MXN)',140)]:
            self.tabla.heading(col,text=titulo); self.tabla.column(col,width=ancho,anchor='w')
        barra=ttk.Scrollbar(hist,orient='vertical',command=self.tabla.yview); self.tabla.configure(yscrollcommand=barra.set)
        barra.pack(side='right',fill='y'); self.tabla.pack(fill='both',expand=True)

    def informar(self,texto,error=False):
        self.estado.set(texto); self.mensaje.configure(foreground='#a12626' if error else '#246447')

    def actualizar(self,numero):
        cuenta,historial=self.banco.consultar(numero)
        self.cuenta=cuenta[0]; self.numero.set(f'{cuenta[0]:04d}')
        self.titular.set('Titular: '+cuenta[1]); self.saldo.set(moneda(cuenta[2]))
        self.tabla.delete(*self.tabla.get_children())
        for fecha,tipo,importe,saldo in historial:
            self.tabla.insert('', 'end',values=(fecha.replace('T',' '),tipo,moneda(importe),moneda(saldo)))

    def crear(self):
        try:
            numero=self.banco.abrir(self.nombre.get()); self.actualizar(numero)
            self.nombre.set(''); self.informar('Cuenta creada correctamente.')
        except (ValueError,sqlite3.Error) as error:
            self.informar(str(error),True)

    def buscar(self):
        try:
            self.actualizar(self.numero.get()); self.informar('Cuenta encontrada.')
        except (ValueError,sqlite3.Error) as error:
            self.cuenta=None; self.titular.set('Titular: —'); self.saldo.set('—')
            self.tabla.delete(*self.tabla.get_children()); self.informar(str(error),True)

    def operar(self,tipo):
        try:
            if self.cuenta is None or self.banco.numero(self.numero.get()) != self.cuenta:
                raise ValueError('Busca una cuenta válida antes de operar.')
            metodo=self.banco.depositar if tipo=='Depósito' else self.banco.retirar
            metodo(self.cuenta,self.importe.get()); self.actualizar(self.cuenta)
            self.importe.set(''); self.informar(tipo+' registrado correctamente.')
        except (ValueError,sqlite3.Error) as error:
            self.informar(str(error),True)

if __name__=='__main__':
    ventana=tk.Tk()
    InterfazBanco(ventana,Banco(BaseDatos()))
    ventana.mainloop()
