import customtkinter as ctk
import tkinter as tk
from ui_components.widgets import LabeledEntry, ResultArea
from calculations import interes_simple, interes_compuesto, valor_presente, valor_futuro, anualidades, tasas, tir_vpn, gradientes
from calculations import utils
import pandas as pd

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('dark-blue')

APP_TITLE = "IngEconomicaApp - Calculadora de Ingeniería Económica (v2)"

TOPICS = [
    ("Interés Simple", "interes_simple"),
    ("Interés Compuesto", "interes_compuesto"),
    ("Valor Presente", "valor_presente"),
    ("Valor Futuro", "valor_futuro"),
    ("Anualidades", "anualidades"),
    ("Tasas: Nominal ↔ Efectiva", "tasas"),
    ("Gradientes (Aritm/Geom)", "gradientes"),
    ("Flujos y TIR", "tir_vpn"),
]

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry('1100x700')
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Sidebar
        sidebar = ctk.CTkFrame(self, width=240)
        sidebar.grid(row=0, column=0, sticky='nswe', padx=12, pady=12)
        sidebar.grid_rowconfigure(10, weight=1)

        ctk.CTkLabel(sidebar, text="Temas", font=ctk.CTkFont(size=18, weight="bold")).grid(row=0, column=0, pady=(10,5))

        for i, (label, name) in enumerate(TOPICS):
            b = ctk.CTkButton(sidebar, text=label, command=lambda n=name: self.show_topic(n))
            b.grid(row=1+i, column=0, sticky='ew', padx=10, pady=6)

        # Main content
        self.content = ctk.CTkFrame(self)
        self.content.grid(row=0, column=1, sticky='nswe', padx=(0,12), pady=12)
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        self.current_frame = None
        self.show_topic(TOPICS[0][1])

    def clear_content(self):
        if self.current_frame:
            self.current_frame.destroy()
            self.current_frame = None

    def show_topic(self, topic_name):
        self.clear_content()
        frame = ctk.CTkFrame(self.content, fg_color="transparent")
        frame.grid(row=0, column=0, sticky='nswe')
        self.current_frame = frame

        title_text = [t[0] for t in TOPICS if t[1]==topic_name][0]
        ctk.CTkLabel(frame, text=title_text, font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, sticky='w', padx=10, pady=10)

        if topic_name == "interes_simple":
            self.render_interes_simple(frame)
        elif topic_name == "interes_compuesto":
            self.render_interes_compuesto(frame)
        elif topic_name == "valor_presente":
            self.render_valor_presente(frame)
        elif topic_name == "valor_futuro":
            self.render_valor_futuro(frame)
        elif topic_name == "anualidades":
            self.render_anualidades(frame)
        elif topic_name == "tasas":
            self.render_tasas(frame)
        elif topic_name == "gradientes":
            self.render_gradientes(frame)
        elif topic_name == "tir_vpn":
            self.render_tir(frame)
        else:
            ctk.CTkLabel(frame, text="Tema en progreso...").grid(row=1, column=0, padx=10, pady=10)

    # ---------- Rendering functions with unit handling and validation ----------
    def render_interes_simple(self, parent):
        frm = ctk.CTkFrame(parent)
        frm.grid(row=1, column=0, sticky='nw', padx=10, pady=10)

        c = LabeledEntry(frm, "Capital (C):")
        c.grid(row=0, column=0, padx=10, pady=6)
        tasa = LabeledEntry(frm, "Tasa anual (%) :")
        tasa.grid(row=1, column=0, padx=10, pady=6)
        tiempo = LabeledEntry(frm, "Tiempo (num):")
        tiempo.grid(row=2, column=0, padx=10, pady=6)

        unidad_var = tk.StringVar(value='años')
        ctk.CTkLabel(frm, text="Unidad de tiempo:").grid(row=3, column=0, sticky='w', padx=10, pady=(6,0))
        unidad_menu = ctk.CTkOptionMenu(frm, values=['años', 'meses', 'días'], variable=unidad_var)
        unidad_menu.grid(row=4, column=0, sticky='w', padx=10, pady=6)

        tipo_var = tk.StringVar(value="total_final")
        r1 = ctk.CTkRadioButton(frm, text="Pagar todo al final (capital+interés)", variable=tipo_var, value="total_final")
        r2 = ctk.CTkRadioButton(frm, text="Pagar solo intereses (periodos)", variable=tipo_var, value="solo_interes")
        r1.grid(row=5, column=0, sticky='w', padx=10, pady=4)
        r2.grid(row=6, column=0, sticky='w', padx=10, pady=4)

        show_table = tk.BooleanVar(value=False)
        chk = ctk.CTkCheckBox(frm, text="Mostrar tabla por periodo", variable=show_table)
        chk.grid(row=7, column=0, sticky='w', padx=10, pady=6)

        result_area = ResultArea(parent)
        result_area.grid(row=1, column=1, sticky='nsew', padx=12, pady=10)
        parent.grid_columnconfigure(1, weight=1)

        def on_calc():
            # validations and conversions
            try:
                C = utils.parse_positive_float(c.get(), "Capital")
                tasa_anual = utils.parse_float(tasa.get(), "Tasa")
                tiempo_num = utils.parse_positive_float(tiempo.get(), "Tiempo")
                unidad = unidad_var.get()
            except ValueError as e:
                result_area.set_text(f"Error: {e}")
                return

            # Convert to periods and periodic rate
            years = utils.time_to_years(tiempo_num, unidad)
            # For simple interest, interest = C * annual_rate * years
            i_decimal = tasa_anual / 100.0
            I, M = interes_simple.calc(C, i_decimal, years)
            text = f'Interés: {I:,.4f}\nMonto total: {M:,.4f}\n(Tasa anual usada: {i_decimal*100:.6f}%, tiempo en años: {years})'
            result_area.set_text(text)
            if show_table.get():
                # table expects integer years; round safely
                df = interes_simple.table(C, i_decimal, int(round(years)) if years>=1 else 1)
                result_area.show_dataframe(df)

        btn = ctk.CTkButton(frm, text="Calcular", command=on_calc)
        btn.grid(row=8, column=0, padx=10, pady=8)

    def render_interes_compuesto(self, parent):
        frm = ctk.CTkFrame(parent)
        frm.grid(row=1, column=0, sticky='nw', padx=10, pady=10)
        c = LabeledEntry(frm, "Capital (C):")
        c.grid(row=0, column=0, padx=10, pady=6)
        tasa = LabeledEntry(frm, "Tasa nominal anual (%) :")
        tasa.grid(row=1, column=0, padx=10, pady=6)
        n = LabeledEntry(frm, "Capitalizaciones por año (n):")
        n.grid(row=2, column=0, padx=10, pady=6)
        tiempo = LabeledEntry(frm, "Tiempo (num):")
        tiempo.grid(row=3, column=0, padx=10, pady=6)

        unidad_var = tk.StringVar(value='años')
        ctk.CTkLabel(frm, text="Unidad de tiempo:").grid(row=4, column=0, sticky='w', padx=10, pady=(6,0))
        unidad_menu = ctk.CTkOptionMenu(frm, values=['años', 'meses', 'días'], variable=unidad_var)
        unidad_menu.grid(row=5, column=0, sticky='w', padx=10, pady=6)

        show_table = tk.BooleanVar(value=False)
        chk = ctk.CTkCheckBox(frm, text="Mostrar tabla por periodo", variable=show_table)
        chk.grid(row=6, column=0, sticky='w', padx=10, pady=6)

        result_area = ResultArea(parent)
        result_area.grid(row=1, column=1, sticky='nsew', padx=12, pady=10)
        parent.grid_columnconfigure(1, weight=1)

        def on_calc():
            try:
                C = utils.parse_positive_float(c.get(), "Capital")
                tasa_nom = utils.parse_float(tasa.get(), "Tasa")
                nper = utils.parse_positive_int(n.get(), "Capitalizaciones por año")
                tiempo_num = utils.parse_positive_float(tiempo.get(), "Tiempo")
                unidad = unidad_var.get()
            except ValueError as e:
                result_area.set_text(f"Error: {e}")
                return

            years = utils.time_to_years(tiempo_num, unidad)
            monto, tasa_periodica = interes_compuesto.calc(C, tasa_nom/100.0, nper, years)
            text = f'Tasa periódica usada: {tasa_periodica*100:.6f}%\nMonto: {monto:,.4f}\n(Tiempo en años: {years})'
            result_area.set_text(text)
            if show_table.get():
                df = interes_compuesto.table(C, tasa_nom/100.0, nper, years)
                result_area.show_dataframe(df)

        btn = ctk.CTkButton(frm, text="Calcular", command=on_calc)
        btn.grid(row=7, column=0, padx=10, pady=8)

    def render_valor_presente(self, parent):
        frm = ctk.CTkFrame(parent)
        frm.grid(row=1, column=0, sticky='nw', padx=10, pady=10)
        f = LabeledEntry(frm, "Flujo futuro (F):")
        f.grid(row=0, column=0, padx=10, pady=6)
        tasa = LabeledEntry(frm, "Tasa anual (%) :")
        tasa.grid(row=1, column=0, padx=10, pady=6)
        tiempo = LabeledEntry(frm, "Tiempo (num):")
        tiempo.grid(row=2, column=0, padx=10, pady=6)
        unidad_var = tk.StringVar(value='años')
        ctk.CTkLabel(frm, text="Unidad de tiempo:").grid(row=3, column=0, sticky='w', padx=10, pady=(6,0))
        unidad_menu = ctk.CTkOptionMenu(frm, values=['años', 'meses', 'días'], variable=unidad_var)
        unidad_menu.grid(row=4, column=0, sticky='w', padx=10, pady=6)

        result_area = ResultArea(parent)
        result_area.grid(row=1, column=1, sticky='nsew', padx=12, pady=10)

        def on_calc():
            try:
                F = utils.parse_positive_float(f.get(), "Flujo futuro")
                tasa_anual = utils.parse_float(tasa.get(), "Tasa")
                tiempo_num = utils.parse_positive_float(tiempo.get(), "Tiempo")
                unidad = unidad_var.get()
            except ValueError as e:
                result_area.set_text(f"Error: {e}")
                return
            years = utils.time_to_years(tiempo_num, unidad)
            PV = valor_presente.calc(F, tasa_anual/100.0, years)
            result_area.set_text(f'Valor presente: {PV:,.4f}\n(Tiempo en años: {years})')

        btn = ctk.CTkButton(frm, text="Calcular", command=on_calc)
        btn.grid(row=5, column=0, padx=10, pady=8)

    def render_valor_futuro(self, parent):
        frm = ctk.CTkFrame(parent)
        frm.grid(row=1, column=0, sticky='nw', padx=10, pady=10)
        p = LabeledEntry(frm, "Valor presente (P):")
        p.grid(row=0, column=0, padx=10, pady=6)
        tasa = LabeledEntry(frm, "Tasa anual (%) :")
        tasa.grid(row=1, column=0, padx=10, pady=6)
        tiempo = LabeledEntry(frm, "Tiempo (num):")
        tiempo.grid(row=2, column=0, padx=10, pady=6)
        unidad_var = tk.StringVar(value='años')
        ctk.CTkLabel(frm, text="Unidad de tiempo:").grid(row=3, column=0, sticky='w', padx=10, pady=(6,0))
        unidad_menu = ctk.CTkOptionMenu(frm, values=['años', 'meses', 'días'], variable=unidad_var)
        unidad_menu.grid(row=4, column=0, sticky='w', padx=10, pady=6)

        result_area = ResultArea(parent)
        result_area.grid(row=1, column=1, sticky='nsew', padx=12, pady=10)

        def on_calc():
            try:
                P = utils.parse_positive_float(p.get(), "Valor presente")
                tasa_anual = utils.parse_float(tasa.get(), "Tasa")
                tiempo_num = utils.parse_positive_float(tiempo.get(), "Tiempo")
                unidad = unidad_var.get()
            except ValueError as e:
                result_area.set_text(f"Error: {e}")
                return
            years = utils.time_to_years(tiempo_num, unidad)
            FV = valor_futuro.calc(P, tasa_anual/100.0, years)
            result_area.set_text(f'Valor futuro: {FV:,.4f}\n(Tiempo en años: {years})')

        btn = ctk.CTkButton(frm, text="Calcular", command=on_calc)
        btn.grid(row=5, column=0, padx=10, pady=8)

    def render_anualidades(self, parent):
        frm = ctk.CTkFrame(parent)
        frm.grid(row=1, column=0, sticky='nw', padx=10, pady=10)
        tipo = tk.StringVar(value='ordinaria')
        ctk.CTkRadioButton(frm, text="Anualidad ordinaria", variable=tipo, value='ordinaria').grid(row=0, column=0, sticky='w', padx=10, pady=4)
        ctk.CTkRadioButton(frm, text="Anualidad vencida (due)", variable=tipo, value='vencida').grid(row=1, column=0, sticky='w', padx=10, pady=4)
        A = LabeledEntry(frm, "Pago periódico (A):")
        A.grid(row=2, column=0, padx=10, pady=6)
        tasa = LabeledEntry(frm, "Tasa anual (%) :")
        tasa.grid(row=3, column=0, padx=10, pady=6)
        n = LabeledEntry(frm, "Número de periodos (n):")
        n.grid(row=4, column=0, padx=10, pady=6)

        unidad_var = tk.StringVar(value='años')
        ctk.CTkLabel(frm, text="Unidad de tiempo de n:").grid(row=5, column=0, sticky='w', padx=10, pady=(6,0))
        unidad_menu = ctk.CTkOptionMenu(frm, values=['años', 'meses', 'días'], variable=unidad_var)
        unidad_menu.grid(row=6, column=0, sticky='w', padx=10, pady=6)

        result_area = ResultArea(parent)
        result_area.grid(row=1, column=1, sticky='nsew', padx=12, pady=10)

        def on_calc():
            try:
                A_val = utils.parse_positive_float(A.get(), "Pago periódico")
                tasa_anual = utils.parse_float(tasa.get(), "Tasa")
                n_num = utils.parse_positive_int(n.get(), "Número de periodos")
                unidad = unidad_var.get()
            except ValueError as e:
                result_area.set_text(f"Error: {e}")
                return

            years = utils.time_to_years(n_num, unidad)
            periods = int(round(years))
            if periods < 1:
                result_area.set_text("Error: El número de periodos calculado es menor a 1. Ajusta la unidad o el valor de n.")
                return

            if tipo.get() == 'ordinaria':
                PV = anualidades.present_value_ordinary(A_val, tasa_anual/100.0, periods)
                FV = anualidades.future_value_ordinary(A_val, tasa_anual/100.0, periods)
            else:
                PV = anualidades.present_value_due(A_val, tasa_anual/100.0, periods)
                FV = anualidades.future_value_due(A_val, tasa_anual/100.0, periods)
            result_area.set_text(f'Valor presente: {PV:,.4f}\nValor futuro: {FV:,.4f}\n(Períodos usados: {periods})')

        btn = ctk.CTkButton(frm, text="Calcular", command=on_calc)
        btn.grid(row=7, column=0, padx=10, pady=8)

    def render_tasas(self, parent):
        frm = ctk.CTkFrame(parent)
        frm.grid(row=1, column=0, sticky='nw', padx=10, pady=10)
        tipo = tk.StringVar(value='nom2ef')
        ctk.CTkRadioButton(frm, text="Nominal → Efectiva", variable=tipo, value='nom2ef').grid(row=0, column=0, sticky='w', padx=10, pady=4)
        ctk.CTkRadioButton(frm, text="Efectiva → Nominal", variable=tipo, value='ef2nom').grid(row=1, column=0, sticky='w', padx=10, pady=4)
        tasa = LabeledEntry(frm, "Tasa (%) :")
        tasa.grid(row=2, column=0, padx=10, pady=6)
        m = LabeledEntry(frm, "Número de capitalizaciones por año (m):")
        m.grid(row=3, column=0, padx=10, pady=6)

        result_area = ResultArea(parent)
        result_area.grid(row=1, column=1, sticky='nsew', padx=12, pady=10)

        def on_calc():
            try:
                t = utils.parse_float(tasa.get(), "Tasa")
                mval = utils.parse_positive_int(m.get(), "m")
            except ValueError as e:
                result_area.set_text(f"Error: {e}")
                return
            if tipo.get()=='nom2ef':
                ef = tasas.nominal_to_effective(t/100.0, mval)
                result_area.set_text(f"Tasa efectiva anual: {ef*100:.6f}%")
            else:
                nom = tasas.effective_to_nominal(t/100.0, mval)
                result_area.set_text(f"Tasa nominal anual (m={mval}): {nom*100:.6f}%")

        btn = ctk.CTkButton(frm, text="Calcular", command=on_calc)
        btn.grid(row=4, column=0, padx=10, pady=8)

    def render_gradientes(self, parent):
        frm = ctk.CTkFrame(parent)
        frm.grid(row=1, column=0, sticky='nw', padx=10, pady=10)
        tipo = tk.StringVar(value='arit')
        ctk.CTkRadioButton(frm, text="Aritmético (G)", variable=tipo, value='arit').grid(row=0, column=0, sticky='w', padx=10, pady=4)
        ctk.CTkRadioButton(frm, text="Geométrico (g)", variable=tipo, value='geom').grid(row=1, column=0, sticky='w', padx=10, pady=4)
        G = LabeledEntry(frm, "Gradiente (G o g):")
        G.grid(row=2, column=0, padx=10, pady=6)
        tasa = LabeledEntry(frm, "Tasa periódica (%) :")
        tasa.grid(row=3, column=0, padx=10, pady=6)
        n = LabeledEntry(frm, "Número de periodos (n):")
        n.grid(row=4, column=0, padx=10, pady=6)

        result_area = ResultArea(parent)
        result_area.grid(row=1, column=1, sticky='nsew', padx=12, pady=10)

        def on_calc():
            try:
                Gv = utils.parse_float(G.get(), "Gradiente")
                tasa_p = utils.parse_float(tasa.get(), "Tasa")
                nper = utils.parse_positive_int(n.get(), "Número de periodos")
            except ValueError as e:
                result_area.set_text(f"Error: {e}")
                return
            if tipo.get()=='arit':
                PV = gradientes.arithmetic_gradient_present(Gv, tasa_p/100.0, nper)
            else:
                PV = gradientes.geometric_gradient_present(Gv, tasa_p/100.0, nper)
            result_area.set_text(f'Valor presente del gradiente: {PV:,.4f}')

        btn = ctk.CTkButton(frm, text="Calcular", command=on_calc)
        btn.grid(row=5, column=0, padx=10, pady=8)

    def render_tir(self, parent):
        frm = ctk.CTkFrame(parent)
        frm.grid(row=1, column=0, sticky='nw', padx=10, pady=10)
        lbl = ctk.CTkLabel(frm, text="Ingrese flujos separados por comas. Ejemplo: -10000,3000,4000,5000")
        lbl.grid(row=0, column=0, padx=10, pady=6)
        flows = LabeledEntry(frm, "Flujos (csv):")
        flows.grid(row=1, column=0, padx=10, pady=6)

        result_area = ResultArea(parent)
        result_area.grid(row=1, column=1, sticky='nsew', padx=12, pady=10)

        def on_calc():
            try:
                vals = [float(x.strip()) for x in flows.get().split(',') if x.strip()!='']
                if len(vals) < 2:
                    raise ValueError("Debes ingresar al menos dos flujos (ej. inversión inicial y flujos futuros).")
            except Exception as e:
                result_area.set_text(f"Error: {e}")
                return
            irr = tir_vpn.irr(vals)
            npv_at_10 = tir_vpn.npv(vals, 0.10)
            result_area.set_text(f"IRR aproximada: {irr*100:.6f}%\nNPV @10%: {npv_at_10:,.4f}")

        btn = ctk.CTkButton(frm, text="Calcular", command=on_calc)
        btn.grid(row=2, column=0, padx=10, pady=8)

if __name__ == '__main__':
    app = App()
    app.mainloop()
