# gui.py adaptado a FreeSimpleGUI
import FreeSimpleGUI as sg
from atm import ATM
from utils import format_currency

sg.theme('DarkAmber')


def login_window():
    layout = [
        [sg.Text('ID de Cuenta')],
        [sg.Input(key='id')],
        [sg.Text('PIN')],
        [sg.Input(key='pin', password_char='*')],
        [sg.Button('Ingresar'), sg.Button('Salir')]
    ]
    return sg.Window('Cajero Automático - Login', layout, finalize=True)


def main_menu(atm: ATM):
    layout = [
        [sg.Text(f"Bienvenido: {atm.current_account['name']}")],
        [sg.Text(f"Saldo Actual: {format_currency(atm.get_balance())}", key='saldo')],
        [sg.Button('Consultar Saldo'), sg.Button('Depositar')],
        [sg.Button('Retirar'), sg.Button('Historial')],
        [sg.Button('Cerrar Sesión')]
    ]
    return sg.Window('Cajero Automático', layout, finalize=True)


def run_gui():
    atm = ATM()
    window = login_window()

    while True:
        event, values = window.read()

        # Salir de la app
        if event in (sg.WIN_CLOSED, 'Salir'):
            break

        # LOGIN
        if event == 'Ingresar':
            acc = values['id'].strip()
            pin = values['pin'].strip()

            if atm.login(acc, pin):
                sg.popup('Ingreso exitoso')
                window.close()
                window = main_menu(atm)
            else:
                sg.popup_error('ID o PIN incorrecto')

        # CONSULTAR SALDO
        if event == 'Consultar Saldo':
            window['saldo'].update(f"Saldo Actual: {format_currency(atm.get_balance())}")

        # DEPOSITAR
        if event == 'Depositar':
            monto = sg.popup_get_text('Ingrese monto a depositar:')
            try:
                monto = float(monto)
                if monto <= 0:
                    raise ValueError

                atm.deposit(monto, 'Depósito desde la interfaz')
                sg.popup('Depósito exitoso')
                window['saldo'].update(f"Saldo Actual: {format_currency(atm.get_balance())}")

            except:
                sg.popup_error('Monto inválido')

        # RETIRAR
        if event == 'Retirar':
            monto = sg.popup_get_text('Ingrese monto a retirar:')
            try:
                monto = float(monto)
                if monto <= 0:
                    raise ValueError

                if atm.withdraw(monto, 'Retiro desde la interfaz'):
                    sg.popup('Retiro exitoso')
                    window['saldo'].update(f"Saldo Actual: {format_currency(atm.get_balance())}")
                else:
                    sg.popup_error('Fondos insuficientes')

            except:
                sg.popup_error('Monto inválido')

        # HISTORIAL
        if event == 'Historial':
            history = atm.get_history()

            if not history:
                sg.popup('No hay transacciones.')
            else:
                texto = ""
                for tx in history:
                    texto += (
                        f"{tx['date']} - "
                        f"{tx['type']} - "
                        f"{format_currency(tx['amount'])} - "
                        f"{tx.get('note', '')}\n"
                    )

                sg.popup_scrolled(texto, title='Historial de Movimientos')

        # CERRAR SESIÓN
        if event == 'Cerrar Sesión':
            atm.logout()
            window.close()
            window = login_window()

    window.close()


if __name__ == '__main__':
    run_gui()
