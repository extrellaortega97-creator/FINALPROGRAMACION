# gui.py adaptado a FreeSimpleGUI (versión robusta)
import FreeSimpleGUI as sg
from atm import ATM
from utils import format_currency
from errors import AuthenticationError, AccountNotFound, InvalidAmount, InsufficientFunds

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
        [sg.Text(f"Bienvenido: {atm.current_account.get('name','') if atm.current_account else ''}")],
        [sg.Text(f"Saldo Actual: {format_currency(atm.get_balance())}", key='saldo')],
        [sg.Button('Consultar Saldo'), sg.Button('Depositar')],
        [sg.Button('Retirar'), sg.Button('Historial')],
        [sg.Button('Transferir'), sg.Button('Cambiar PIN')],
        [sg.Button('Cerrar Sesión')]
    ]
    return sg.Window('Cajero Automático', layout, finalize=True)

def run_gui():
    atm = ATM()
    window = login_window()

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, 'Salir'):
            break

        try:
            if event == 'Ingresar':
                acc = (values.get('id') or '').strip()
                pin = (values.get('pin') or '').strip()
                if not acc or not pin:
                    sg.popup_error('Ingrese ID y PIN')
                    continue
                atm.login(acc, pin)
                sg.popup('Ingreso exitoso')
                window.close()
                window = main_menu(atm)

            elif event == 'Consultar Saldo':
                window['saldo'].update(f"Saldo Actual: {format_currency(atm.get_balance())}")

            elif event == 'Depositar':
                monto = sg.popup_get_text('Ingrese monto a depositar:')
                if monto is None:
                    continue
                try:
                    atm.deposit(monto, 'Depósito desde la interfaz')
                    sg.popup('Depósito exitoso')
                    window['saldo'].update(f"Saldo Actual: {format_currency(atm.get_balance())}")
                except InvalidAmount as e:
                    sg.popup_error(str(e))

            elif event == 'Retirar':
                monto = sg.popup_get_text('Ingrese monto a retirar:')
                if monto is None:
                    continue
                try:
                    atm.withdraw(monto, 'Retiro desde la interfaz')
                    sg.popup('Retiro exitoso')
                    window['saldo'].update(f"Saldo Actual: {format_currency(atm.get_balance())}")
                except InvalidAmount as e:
                    sg.popup_error(str(e))
                except InsufficientFunds as e:
                    sg.popup_error(str(e))

            elif event == 'Historial':
                history = atm.get_history()
                if not history:
                    sg.popup('No hay transacciones.')
                else:
                    texto = ""
                    for tx in history:
                        texto += (
                            f"{tx.get('date','')} - "
                            f"{tx.get('type','')} - "
                            f"{format_currency(tx.get('amount',0))} - "
                            f"{tx.get('note','')}\n"
                        )
                    sg.popup_scrolled(texto, title='Historial de Movimientos')

            elif event == 'Transferir':
                to_acc = sg.popup_get_text('Ingrese ID de cuenta destino:')
                if to_acc is None:
                    continue
                monto = sg.popup_get_text('Ingrese monto a transferir:')
                if monto is None:
                    continue
                try:
                    atm.transfer(to_acc.strip(), monto, 'Transferencia desde la interfaz')
                    sg.popup('Transferencia realizada')
                    window['saldo'].update(f"Saldo Actual: {format_currency(atm.get_balance())}")
                except (InvalidAmount, InsufficientFunds, AccountNotFound) as e:
                    sg.popup_error(str(e))

            elif event == 'Cambiar PIN':
                old = sg.popup_get_text('Ingrese PIN actual:', password_char='*')
                if old is None:
                    continue
                new = sg.popup_get_text('Ingrese nuevo PIN:', password_char='*')
                if new is None:
                    continue
                try:
                    atm.change_pin(old, new)
                    sg.popup('PIN cambiado correctamente')
                except AuthenticationError as e:
                    sg.popup_error(str(e))

            elif event == 'Cerrar Sesión':
                atm.logout()
                window.close()
                window = login_window()

        except AuthenticationError as e:
            sg.popup_error(str(e))
        except AccountNotFound as e:
            sg.popup_error(str(e))
        except Exception as e:
            sg.popup_error(f"Error inesperado: {e}")

    window.close()


if __name__ == '__main__':
    run_gui()
