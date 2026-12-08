"""Persistencia y reglas bancarias. Todos los saldos se guardan en centavos."""
import sqlite3
import re
from datetime import datetime
from contextlib import closing
from pathlib import Path

class BaseDatos:
    def __init__(self, ruta=None):
        self.ruta = ruta or Path(__file__).with_name('banco.sqlite3')
        with closing(self.conectar()) as con, con:
            con.executescript('''CREATE TABLE IF NOT EXISTS cuentas (
                numero INTEGER PRIMARY KEY AUTOINCREMENT, titular TEXT NOT NULL,
                saldo INTEGER NOT NULL DEFAULT 0 CHECK(saldo >= 0));
                CREATE TABLE IF NOT EXISTS movimientos (
                id INTEGER PRIMARY KEY AUTOINCREMENT, cuenta INTEGER NOT NULL REFERENCES cuentas(numero),
                tipo TEXT NOT NULL CHECK(tipo IN ('Depósito','Retiro')),
                importe INTEGER NOT NULL CHECK(importe > 0), fecha TEXT NOT NULL,
                saldo INTEGER NOT NULL CHECK(saldo >= 0));''')

    def conectar(self):
        con = sqlite3.connect(self.ruta)
        con.execute('PRAGMA foreign_keys = ON')
        return con

    def crear(self, titular):
        with closing(self.conectar()) as con, con:
            return con.execute('INSERT INTO cuentas(titular) VALUES (?)', (titular,)).lastrowid

    def consultar(self, numero):
        with closing(self.conectar()) as con, con:
            con.execute('BEGIN')
            cuenta = con.execute('SELECT numero,titular,saldo FROM cuentas WHERE numero=?', (numero,)).fetchone()
            if cuenta is None:
                raise ValueError('La cuenta no existe.')
            historial = con.execute('SELECT fecha,tipo,importe,saldo FROM movimientos WHERE cuenta=? ORDER BY id', (numero,)).fetchall()
            return cuenta, historial

    def operar(self, numero, tipo, importe):
        # El bloqueo de escritura evita que dos retiros utilicen el mismo saldo.
        with closing(self.conectar()) as con, con:
            con.execute('BEGIN IMMEDIATE')
            fila = con.execute('SELECT saldo FROM cuentas WHERE numero=?', (numero,)).fetchone()
            if fila is None:
                raise ValueError('La cuenta no existe.')
            saldo = fila[0] + (importe if tipo == 'Depósito' else -importe)
            if saldo < 0:
                raise ValueError('Saldo insuficiente.')
            if saldo > 10**14:
                raise ValueError('Se supera el saldo máximo de demostración.')
            con.execute('UPDATE cuentas SET saldo=? WHERE numero=?', (saldo, numero))
            con.execute('INSERT INTO movimientos(cuenta,tipo,importe,fecha,saldo) VALUES (?,?,?,?,?)',
                        (numero,tipo,importe,datetime.now().astimezone().isoformat(timespec='seconds'),saldo))
            return saldo

class Banco:
    def __init__(self, datos):
        self.datos = datos

    def abrir(self, titular):
        titular = ' '.join(titular.split())
        partes = titular.split()
        if len(partes) < 2 or len(titular) > 100 or not all(p.replace('-', '').replace("'", '').isalpha() for p in partes):
            raise ValueError('Escribe nombre y apellido completos, sin números.')
        return self.datos.crear(titular)

    @staticmethod
    def numero(texto):
        texto = str(texto).strip()
        if not re.fullmatch(r'[0-9]{1,18}', texto) or int(texto) == 0:
            raise ValueError('Número de cuenta inválido.')
        return int(texto)

    @staticmethod
    def centavos(texto):
        texto = texto.strip()
        if not re.fullmatch(r'[0-9]{1,12}(?:\.[0-9]{1,2})?', texto):
            raise ValueError('Importe inválido: usa números positivos y hasta dos decimales.')
        entero, _, decimal = texto.partition('.')
        valor = int(entero)*100 + int(decimal.ljust(2,'0'))
        if valor <= 0:
            raise ValueError('El importe debe ser mayor que cero.')
        return valor

    def consultar(self, numero):
        return self.datos.consultar(self.numero(numero))

    def depositar(self, numero, importe):
        return self.datos.operar(self.numero(numero), 'Depósito', self.centavos(importe))

    def retirar(self, numero, importe):
        return self.datos.operar(self.numero(numero), 'Retiro', self.centavos(importe))
